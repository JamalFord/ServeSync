"""ServeSync: automated tests for sign-in, sessions and account administration (UC-01, UC-08).

Covers the rules behind FR-2 (user management and authentication):
  * PINs are validated, unique, and stored only as a salted hash
  * signing in starts a session but never a shift (client requirement)
  * one session per employee, lockout after repeated wrong PINs, session expiry
  * only an Administrator can manage accounts, and cannot lock themself out
  * deactivation, PIN reset and "end session" take effect immediately

Each test builds a temporary SQLite database with the same seed script and
start-up migrations the API uses, then deletes it. No network access is needed.

    python3 tests/test_user_management.py
"""
import os, sys, tempfile, unittest
from datetime import timedelta
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'backend'))
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'database'))
from service import Database, Service, APIError, now, stamp
from seed_database import seed_sqlite
from migrations import ensure_schema

SECRET = 'servesync-super-secret-lookup-key-2026-sprint3'
# Demo accounts created by database/seed_database.py.
ADMIN_PIN, SECOND_ADMIN_PIN, MANAGER_PIN, FOH_PIN = '1234', '3456', '2345', '4567'
quiet = lambda *args: None


class UserManagementTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.NamedTemporaryFile(suffix='.db', delete=False)
        self.tmp.close()
        seed_sqlite(self.tmp.name, verbose=False)
        self.db = Database(self.tmp.name)
        self.assertTrue(ensure_schema(self.db, log=quiet))
        self.service = Service(self.db, SECRET)
        self.token = self.login(ADMIN_PIN)['token']          # Salem Marye, Administrator

    def tearDown(self):
        try: os.unlink(self.tmp.name)
        except OSError: pass

    # --- helpers --------------------------------------------------------------
    def login(self, pin, device='test-device'):
        return self.service.login({'pin': pin}, device)

    def call(self, method, path, data=None, token=None):
        return self.service.request(method, path, data or {}, self.token if token is None else token)

    def fails(self, status, function):
        with self.assertRaises(APIError) as caught:
            function()
        self.assertEqual(caught.exception.status, status, caught.exception.message)
        return caught.exception.message

    def add(self, pin='7777', role='FOH Staff', name='Test Employee'):
        return self.call('POST', '/users', {'full_name': name, 'role': role, 'pin': pin})['user']

    def user(self, name):
        return [u for u in self.call('GET', '/users')['users'] if u['full_name'] == name][0]

    def count(self, sql, params=()):
        with self.db.transaction() as q:
            return q.one(sql, params)['n']

    # --- creating accounts ------------------------------------------------------
    def test_new_account_stores_only_a_hash(self):
        created = self.add(pin='7777')
        self.assertNotIn('pin', created)
        self.assertEqual((created['role'], created['account_status']), ('FOH Staff', 'Active'))
        with self.db.transaction() as q:
            row = q.one('SELECT * FROM Users WHERE user_id=%s', (created['user_id'],))
        self.assertTrue(row['access_code'].startswith(('scrypt$', 'pbkdf2$')))
        self.assertNotIn('7777', row['access_code'])
        self.assertEqual(len(row['pin_lookup']), 64)
        self.assertEqual(self.login('7777')['user']['user_id'], created['user_id'])

    def test_duplicate_pin_is_rejected(self):
        message = self.fails(409, lambda: self.add(pin=MANAGER_PIN))
        self.assertIn('already assigned', message)

    def test_pin_format_and_leading_zero(self):
        for bad in ('123', '12345', '12a4', '', '１２３４', 1234):          # too short, too long, not digits, not text
            self.fails(400, lambda: self.add(pin=bad))
        self.add(pin='0012')
        self.assertIn('token', self.login('0012'))

    def test_name_and_role_are_validated(self):
        self.fails(400, lambda: self.add(name='   '))
        self.fails(400, lambda: self.add(name='x' * 101))
        self.fails(400, lambda: self.add(role='Chef'))
        self.assertEqual(self.add(name='x' * 100)['full_name'], 'x' * 100)        # 100 characters is allowed

    # --- signing in and out -------------------------------------------------------
    def test_login_starts_a_session_but_not_a_shift(self):
        result = self.login(FOH_PIN)
        self.assertFalse(result['shift_status']['is_clocked_in'])
        user_id = result['user']['user_id']
        self.assertEqual(self.call('GET', '/me', token=result['token'])['user']['user_id'], user_id)
        self.assertEqual(self.count('SELECT COUNT(*) AS n FROM Sessions WHERE user_id=%s', (user_id,)), 1)
        self.assertEqual(self.count('SELECT COUNT(*) AS n FROM Payroll WHERE user_id=%s', (user_id,)), 0)

    def test_wrong_pin_creates_no_session(self):
        self.assertEqual(self.fails(401, lambda: self.login('9999')), 'Invalid Code')
        self.assertEqual(self.count('SELECT COUNT(*) AS n FROM Sessions'), 1)       # only the administrator's
        self.assertEqual(self.count('SELECT COUNT(*) AS n FROM Payroll'), 0)

    def test_second_login_is_refused_while_a_session_is_open(self):
        self.fails(409, lambda: self.login(ADMIN_PIN, 'second-device'))
        self.call('GET', '/me')                                                      # the first session still works

    def test_logout_ends_the_session_and_leaves_the_shift_open(self):
        self.call('POST', '/clock-in')
        self.assertIn('Active shifts remain open', self.call('POST', '/logout')['message'])
        self.fails(401, lambda: self.call('GET', '/me'))
        with self.db.transaction() as q:
            self.assertIsNone(q.one('SELECT clock_out FROM Payroll')['clock_out'])
        self.assertTrue(self.login(ADMIN_PIN)['shift_status']['is_clocked_in'])

    def test_lockout_after_five_wrong_pins(self):
        for _ in range(5):
            self.fails(401, lambda: self.login('9999', 'device-a'))
        message = self.fails(429, lambda: self.login(MANAGER_PIN, 'device-a'))     # a correct PIN is refused too
        self.assertIn('Too many failed attempts', message)
        self.assertIn('token', self.login(MANAGER_PIN, 'device-b'))                # other devices are not locked

    def test_expired_session_is_rejected_and_the_shift_stays_open(self):
        self.call('POST', '/clock-in')
        with self.db.transaction() as q:
            q.run('UPDATE Sessions SET expires_at=%s', (stamp(now() - timedelta(seconds=5)),))
        self.fails(401, lambda: self.call('GET', '/me'))
        with self.db.transaction() as q:
            self.assertIsNone(q.one('SELECT clock_out FROM Payroll')['clock_out'])

    # --- who may manage accounts --------------------------------------------------
    def test_foh_staff_cannot_manage_accounts_or_see_payroll(self):
        token = self.login(FOH_PIN)['token']
        self.fails(403, lambda: self.call('GET', '/users', token=token))
        self.fails(403, lambda: self.call('POST', '/users', {'full_name': 'X', 'role': 'FOH Staff', 'pin': '7777'}, token))
        self.fails(403, lambda: self.call('GET', '/payroll', token=token))
        self.assertIn('records', self.call('GET', '/orders', token=token))          # ordinary work is still allowed

    def test_manager_cannot_manage_accounts(self):
        token = self.login(MANAGER_PIN)['token']
        self.fails(403, lambda: self.call('GET', '/users', token=token))
        self.fails(403, lambda: self.call('DELETE', f"/users/{self.user('Sneha Patel')['user_id']}", token=token))

    def test_own_account_cannot_be_deactivated_or_demoted(self):
        path = f"/users/{self.user('Salem Marye')['user_id']}"
        self.fails(409, lambda: self.call('DELETE', path))
        self.fails(409, lambda: self.call('PATCH', path, {'role': 'FOH Staff'}))
        self.assertEqual(self.user('Salem Marye')['role'], 'Administrator')

    def test_role_change_applies_immediately(self):
        other_admin = self.login(SECOND_ADMIN_PIN)                                   # Jamal Ford, Administrator
        self.call('GET', '/users', token=other_admin['token'])
        self.call('PATCH', f"/users/{other_admin['user']['user_id']}", {'role': 'FOH Staff'})
        self.fails(403, lambda: self.call('GET', '/users', token=other_admin['token']))

    # --- deactivation, PIN reset, ending a session --------------------------------
    def test_deactivation_keeps_the_record_and_blocks_login(self):
        staff = self.login(FOH_PIN)
        path = f"/users/{staff['user']['user_id']}"
        self.assertEqual(self.call('DELETE', path)['user']['account_status'], 'Inactive')
        self.fails(401, lambda: self.call('GET', '/me', token=staff['token']))       # signed out at once
        self.assertEqual(self.fails(401, lambda: self.login(FOH_PIN)), 'Invalid Code')
        self.assertEqual(self.user('Sneha Patel')['account_status'], 'Inactive')    # the record is kept
        self.call('PATCH', path, {'account_status': 'Active'})
        self.assertIn('token', self.login(FOH_PIN))

    def test_pin_reset_ends_the_session_and_replaces_the_pin(self):
        staff = self.login(FOH_PIN)
        self.call('PATCH', f"/users/{staff['user']['user_id']}", {'pin': '8888'})
        self.fails(401, lambda: self.call('GET', '/me', token=staff['token']))
        self.fails(401, lambda: self.login(FOH_PIN, 'device-b'))                    # the old PIN no longer works
        self.assertEqual(self.login('8888', 'device-c')['user']['full_name'], 'Sneha Patel')

    def test_administrator_can_end_another_employees_session(self):
        staff = self.login(FOH_PIN)
        result = self.call('POST', f"/users/{staff['user']['user_id']}/end-session")
        self.assertEqual(result['message'], 'Session revoked.')
        self.fails(401, lambda: self.call('GET', '/me', token=staff['token']))
        self.assertIn('token', self.login(FOH_PIN))
        self.fails(404, lambda: self.call('POST', '/users/9999/end-session'))

    # --- first-time setup ---------------------------------------------------------
    def test_bootstrap_only_works_on_an_empty_database(self):
        self.fails(409, lambda: self.service.bootstrap('Another Admin', '1111'))    # accounts already exist
        with self.db.transaction() as q:
            q.run('DELETE FROM Sessions')
            q.run('DELETE FROM Users')
        first = self.service.bootstrap('First Admin', '0001')
        self.assertEqual(first['role'], 'Administrator')
        self.assertEqual(self.login('0001')['user']['full_name'], 'First Admin')
        self.fails(409, lambda: self.service.bootstrap('Second Admin', '0002'))


if __name__ == '__main__':
    unittest.main(verbosity=2)
