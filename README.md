# ServeSync: Restaurant Management System

ServeSync is a restaurant management app for front-of-house staff, managers and
administrators. One Flutter app runs on the web, Android and iOS and talks to a
Python REST API backed by MySQL.

- **Live web app:** <https://jamalford.github.io/ServeSync/>
- **Android APK:** <https://github.com/JamalFord/ServeSync/releases/latest>
- **API status:** <https://servesync-production-d1da.up.railway.app/health>
- **Source code:** <https://github.com/JamalFord/ServeSync>

- **Course:** Software Engineering (CTW XLS Group ACS66), Fall Semester 2026
- **Guide:** Dr. Tushara Sadasivuni
- **Group 1:** Jamal F., Kristian N., Mason M. (Coordinator), Salem M., Sneha P.
- **Version:** 1.4.0 (final submission)

## Contents

1. [Try it without installing anything](#1-try-it-without-installing-anything)
2. [Key features](#2-key-features)
3. [Dependencies](#3-dependencies)
4. [Set up and run on your computer](#4-set-up-and-run-on-your-computer)
5. [Configuration](#5-configuration)
6. [Tests](#6-tests)
7. [Architecture and database](#7-architecture-and-database)
8. [Deployment](#8-deployment)
9. [Repository layout](#9-repository-layout)
10. [Known limitations](#10-known-limitations)

---

## 1. Try it without installing anything

1. Open the [live web app](https://jamalford.github.io/ServeSync/) on a computer
   or phone, or install the [Android APK](https://github.com/JamalFord/ServeSync/releases/latest).
2. Sign in with a demo PIN, or tap a name under **Quick Demo Profiles**.

| Role | Employee | Demo PIN | Can use |
| :--- | :--- | :--- | :--- |
| Administrator | Salem Marye | `1234` | Everything |
| Administrator | Jamal Ford | `3456` | Everything |
| Manager | Kristian Napier | `2345` | Everything except User Accounts, Payroll and Hiring |
| FOH Staff | Sneha Patel | `4567` | Orders, kitchen display, reservations, delivery orders, logging customer service issues and reviews; view-only elsewhere |
| FOH Staff | Mason Mathias | `5678` | Same as above |

The header shows **Cloud** when the app is connected to the API and **Offline**
when it could not reach it and is running on built-in demo data.

If a PIN is already signed in on another device, the login screen offers
**Sign in here**, which signs the other device out.

> These are shared demo accounts on a public demo system. Do not enter real personal data.

---

## 2. Key features

The system implements the twelve features defined in Sprint 1 and the three
features the client added later.

| No. | Feature | Where it is in the app |
| :--- | :--- | :--- |
| 1 | Incoming inventory and supplier management | **Inventory → Supplier Orders**: create a purchase order, receive a full or partial delivery (stock goes up), cancel a pending order. **Manage → Suppliers**: supplier contacts. |
| 2 | User management | **PIN keypad** to sign in. **Manage → User Accounts**: create, edit, deactivate, reset a PIN, end a session. |
| 3 | Supply database with permissions | **Inventory**: stock list with low-stock alerts; add and edit items; stock adjustment with a reason. Changes are limited to Manager and Administrator. |
| 4 | Payroll | **Manage → Payroll**: hours and pay per employee, pay rates, shift adjustment with a reason, mark as paid. |
| 5 | Employee management and time tracking | **Shifts**: clock in and clock out, separate from signing in and out. |
| 6 | Spoilage tracking | **Inventory → Spoilage**: record spoilage with a reason; stock is deducted once and logged. |
| 7 | Reservation management | **Manage → Reservations**: book, edit, seat, cancel, mark a no-show. Double bookings and parties larger than the table are refused. |
| 8 | AI-powered review summary | **AI Copilot → Reviews**: review list, rating breakdown, written summary of strengths and complaints, Google import. |
| 9 | Order management | **Floor Plan**, **Quick POS**, **Kitchen (KDS)**: seat a party, take an order by seat, send it to the kitchen. Orders are saved, stock is deducted by recipe, and every device shows the same kitchen queue. |
| 10 | AI-powered consumption analytics | **AI Copilot → Demand**: usage per item, days of stock left, projected stock-out date, suggested order quantity, and a button that creates the purchase order. |
| 11 | Customer service administration | **Manage → Customer Service**: log an issue, search, start, resolve with notes. |
| 12 | Applications and hiring | **Manage → Hiring**: applicants, hiring stages, notes, hire (creates the staff account), onboarding status. |
| 13 | Menu management (client addition) | **Manage → Menu & Prices**: add, edit and remove items, mark unavailable. The Quick POS menu follows the saved menu. |
| 14 | Price management (client addition) | **Manage → Menu & Prices**: change a price. Each change records who, when, the old price and the new price; existing orders keep their prices. |
| 15 | Delivery platform integration (client addition) | **Manage → Delivery Orders**: connection status for DoorDash and Uber Eats, order details, status updates. Delivery orders also appear on the kitchen display. |

Also in the app: an **AI Copilot chat** that answers questions from the
restaurant's live data, four colour **themes**, and an **offline demo mode**.

**Where to see the common actions**

- **Search:** the search box at the top of **Quick POS** (menu items) and of
  **Manage → Customer Service** (issues).
- **Add new data:** the button at the bottom right of each Manage screen (new
  reservation, issue, supplier, menu item, user, applicant); **Add item** and
  **New Order** on the Inventory tab; **Add review** on AI Copilot → Reviews.
- **Update existing data:** **Edit** and **Change price** on a menu item, **Edit**
  on a reservation, supplier, inventory item or user, **Adjust** on a payroll record.

---

## 3. Dependencies

| To do this | You need |
| :--- | :--- |
| Run the API on your computer | Python 3.9 or newer. Nothing to install: with the local SQLite database it uses only the standard library. |
| Run the API on MySQL | MySQL 8 and `pip install -r backend/requirements.txt` (`PyMySQL`; `anthropic` is only used if a Claude key is set). |
| Run the app | [Flutter](https://docs.flutter.dev/get-started/install) 3.24.5 (the version the automated builds use; Dart 3.5.4 or newer) and Chrome for the web build. |
| Build for Android | Android SDK and JDK 17. The app needs Android 6.0 (API 23) or newer. |
| Build for iOS | macOS with Xcode and CocoaPods. The app targets iOS 12 or newer. |

Flutter packages (installed by `flutter pub get`): `http`, `shared_preferences`,
`google_fonts`, `intl`, `uuid`, `cupertino_icons`; for development `flutter_test`
and `flutter_lints`. `google_fonts` downloads the app's fonts the first time it
runs, so the first start needs an internet connection to look right.

---

## 4. Set up and run on your computer

All commands are run from the repository root unless a `cd` is shown.

### Step 1. Start the API

```bash
./scripts/run_backend.sh
```

On Windows use `scripts\run_backend.bat`.

The script creates a local SQLite database with demo data the first time it
runs (`database/servesync_dev.db`) and starts the API at
<http://127.0.0.1:8000>. Check it with:

```bash
curl http://127.0.0.1:8000/health
```

To start again with fresh demo data, stop the API, delete
`database/servesync_dev.db`, and run the script again.

### Step 2. Start the app against your API

In a second terminal:

```bash
cd mobile
flutter pub get
flutter run -d chrome --dart-define=API_BASE_URL=http://127.0.0.1:8000
```

Sign in with a demo PIN from section 1. The header should show **Cloud**.

Without `--dart-define` the app uses the hosted API, so `flutter run -d chrome`
alone is enough to run the app if you do not need a local API.

Local API testing was done with the web build. To run on a phone or emulator,
use `flutter run` and pick the device; the hosted API (the default) is the
simplest choice there, because Android and iOS need extra settings before they
allow plain `http://` connections, and this project does not include them.

### Optional. Run the API on MySQL instead of SQLite

Use an **empty** database: if a core table is missing, the API loads the full
schema, which recreates every table.

```bash
python3 -m pip install -r backend/requirements.txt
export DB_HOST=127.0.0.1 DB_PORT=3306 DB_NAME=servesync
export DB_USER=your_user DB_PASSWORD=your_password
export PIN_LOOKUP_SECRET=replace-with-a-random-secret-at-least-32-characters
python3 backend/server.py
```

On start the API creates the tables from `backend/railway_full_schema.sql`,
adds the demo staff, applies the additions in `backend/migrations.py`, and
prints `[Init]` and `[Migrate]` lines as it goes.

---

## 5. Configuration

### API (environment variables)

`backend/env.example` lists the same settings. The API reads them from the
environment; it does not load a `.env` file.

| Variable | Default | Purpose |
| :--- | :--- | :--- |
| `PORT` | `8000` | Port the API listens on. Railway sets this itself. |
| `API_HOST` | `0.0.0.0` (`127.0.0.1` in the run script) | Address the API listens on. |
| `DB_HOST`, `DB_PORT`, `DB_USER`, `DB_PASSWORD`, `DB_NAME` | local MySQL as `root`, database `servesync` | MySQL connection. `MYSQLHOST`, `MYSQLPORT`, `MYSQLUSER`, `MYSQLPASSWORD` and `MYSQLDATABASE` (the names Railway provides) are read as well. |
| `SQLITE_PATH` | not set | Use this SQLite file instead of MySQL. A `DB_NAME` ending in `.db` does the same. |
| `PIN_LOOKUP_SECRET` | a public development value | Secret used to look an account up from its PIN (32 characters or more). Set your own value before first start on any real deployment. Changing it later means every PIN has to be reset. |
| `GEMINI_API` | not set | Google Gemini key. When set, Gemini writes the review summary, the forecast summary and the Copilot answers. `GEMINI_API_KEY` and `GOOGLE_API_KEY` are accepted too. |
| `GEMINI_MODEL` | `gemini-flash-latest` | Gemini model to use. |
| `ANTHROPIC_API_KEY` | not set | Claude key, used when no Gemini key is set. |
| `SERVESYNC_AI_MODEL` | `claude-opus-5-5` | Claude model to use. |
| `GOOGLE_PLACES_API_KEY`, `GOOGLE_PLACE_ID` | not set | Enable **Import from Google** for customer reviews. |
| `DOORDASH_WEBHOOK_SECRET`, `UBEREATS_WEBHOOK_SECRET` | not set | Shared secret a delivery platform sends as a Bearer token to `POST /delivery/webhook/doordash` or `/ubereats`. A platform shows "Not connected" until its secret is set. |
| `DOORDASH_STATUS_URL`, `DOORDASH_API_TOKEN` (and the `UBEREATS_` pair) | not set | Where to send order status updates back to the platform. |

Everything from `GEMINI_API` down is optional. Without an AI key the same
screens work and a built-in engine writes the summaries and answers from the
same data. All figures (ratings, usage, days of stock left, order quantities)
are always calculated from the database, with or without an AI key.

### App (build-time setting)

| Setting | Default | Purpose |
| :--- | :--- | :--- |
| `--dart-define=API_BASE_URL=...` | the hosted API | Which API the app talks to. Pass it to `flutter run` or `flutter build`. |

---

## 6. Tests

```bash
./scripts/run_tests.sh           # backend tests
./scripts/run_tests.sh --all     # backend tests, then the app tests
```

On Windows use `scripts\run_tests.bat`. The same checks by hand:

```bash
python3 -m unittest discover -s tests -p 'test_*.py'
cd mobile && flutter analyze && flutter test
```

| Suite | Tests | Covers |
| :--- | :--- | :--- |
| `tests/test_user_management.py` | 18 | Sign-in, sessions, lockout, account administration, role rules |
| `tests/test_sprint3_backend.py` | 5 | Shifts, purchase orders and deliveries, spoilage, role restrictions |
| `tests/test_sprint4_features.py` | 26 | Reservations, orders, kitchen tickets, reviews, forecast, suppliers, inventory, payroll, hiring, service issues, menu and prices, delivery orders, AI Copilot, status checks |
| `mobile/test/` | 26 | The API client and the Manage screens (widget tests) |

The backend tests build a temporary SQLite database for every test and need no
network. `flutter analyze` reports no issues.

`tests/run_section10_live.py` runs the documented test cases for sign-in,
purchase orders, user accounts and spoilage over HTTP against a running API. It
creates test accounts and records, so point it at a local API. It asks you to
confirm and then for an Administrator PIN (`1234` on the local demo data):

```bash
python3 tests/run_section10_live.py --base-url http://127.0.0.1:8000
```

It writes its results to `tests/section10-live-results.md` (`--report` names
another file). Add `--lockout` to include the lockout case, which blocks
sign-in from your computer for five minutes afterwards.

---

## 7. Architecture and database

```text
┌──────────────────────────────┐
│ Flutter app (mobile/)        │   web · Android · iOS
└──────────────┬───────────────┘
               │ HTTPS · JSON · Bearer session token
               ▼
┌──────────────────────────────┐
│ REST API (backend/)          │   Python standard-library HTTP server
│ server.py → service.py       │   sign-in, roles, one transaction per request
│            → features.py     │   feature routes
│            → insights.py     │   review and stock analysis, AI providers
└──────────────┬───────────────┘
               │ SQL (bound parameters)
               ▼
┌──────────────────────────────┐
│ MySQL 8 (hosted)             │   schema: backend/railway_full_schema.sql
│ SQLite (local runs, tests)   │         + backend/migrations.py
└──────────────────────────────┘
```

- The app never connects to the database. Every read and write goes through the API.
- PINs are stored only as salted hashes. A keyed lookup value finds the account,
  so signing in needs no username.
- Signing in and clocking in are separate (a client requirement). Signing out
  does not end an open shift.
- The API checks the caller's role on every request. The app also hides what a
  role cannot use.
- Each employee has one session at a time. Five wrong PINs from one device lock
  that device out for five minutes.
- The kitchen display on every device reads the open tickets from the API every
  five seconds, so all devices show the same queue.

### Database tables and where each one appears

The database has 23 tables: 19 from `railway_full_schema.sql` and 4 added by
`migrations.py`. Every table is read and written only through the API.

| Table | Holds | Shown in the app |
| :--- | :--- | :--- |
| `Users` | Staff accounts, role, hashed PIN, pay rate | PIN keypad; Manage → User Accounts |
| `Sessions`, `Login_Attempts`, `User_Management_Lock` | Sign-in sessions, wrong-PIN counter, a lock for account changes | No screen of their own; "End session" in User Accounts |
| `Payroll` | One row per shift: clock in, clock out, hours, rate, pay, status | Shifts; Manage → Payroll |
| `Dining_Tables` | Tables and seats | Table picker in Manage → Reservations |
| `Reservations` | Bookings | Manage → Reservations |
| `Menu_Items` | The menu and current prices | Quick POS; Manage → Menu & Prices |
| `Menu_Price_History` | Every price change | Manage → Menu & Prices → Price history |
| `Menu_Item_Ingredients` | Recipe: stock used per menu item | Used when an order is saved; no screen |
| `Customer_Orders`, `Order_Items` | Dine-in and delivery orders with their lines | Quick POS; Kitchen (KDS); Manage → Delivery Orders |
| `Inventory` | Stock on hand and reorder levels | Inventory; AI Copilot → Demand |
| `Inventory_Transactions` | Audit log of every stock change | Feeds AI Copilot → Demand |
| `Inventory_Spoilage` | Spoilage records | Inventory → Spoilage |
| `Suppliers` | Supplier contacts | Manage → Suppliers; Inventory → Supplier Orders |
| `Supplier_Orders`, `Supplier_Order_Items` | Purchase orders and their lines | Inventory → Supplier Orders |
| `Delivery_Receipts` | One row per delivery received | Created by "Receive"; no screen |
| `Job_Applicants` | Applicants, stage, onboarding status | Manage → Hiring |
| `Customer_Service_Issues` | Issues and their resolution | Manage → Customer Service |
| `Customer_Reviews` | Reviews and ratings | AI Copilot → Reviews |
| `Review_Summaries` | Saved review summaries | AI Copilot → Reviews |

The routes are in `backend/service.py` (`Service.request`) and
`backend/features.py` (`dispatch`). `mobile/lib/services/api_client.dart` lists
every call the app makes, with the shape of each answer.

---

## 8. Deployment

| Part | Where | How it is updated |
| :--- | :--- | :--- |
| Web app | GitHub Pages | `.github/workflows/deploy_web.yml` builds and publishes on every push to `main` that changes `mobile/`. Pages must be set to **Source: GitHub Actions**. |
| Android APK | GitHub Releases | `.github/workflows/build_apk.yml` builds the APK and publishes a release on the same pushes. |
| API | Railway service, root directory `/backend`, start command from `backend/Procfile` | Deployed from `main`. If a push does not start a deployment, use **Deploy latest commit** in the Railway dashboard (**Redeploy** rebuilds the previous commit). |
| Database | Railway MySQL | The API creates and updates the schema itself on start. Nothing is dropped once the tables exist. |

Health checks:

- `GET /health` shows that the API is running, its version, and which AI
  provider has a key (never the key itself).
- `GET /db-test` shows that the database is reachable, with the number of
  staff accounts and the table names.

---

## 9. Repository layout

```text
ServeSync/
├── README.md
├── backend/                     REST API (Railway service root)
│   ├── server.py                HTTP server, database start-up
│   ├── service.py               Sign-in, sessions, roles, core business rules
│   ├── features.py              Feature routes (orders, reservations, menu, delivery, ...)
│   ├── insights.py              Review summary, stock forecast, AI providers
│   ├── migrations.py            Tables, columns and demo rows added after the base schema
│   ├── railway_full_schema.sql  Base MySQL schema and demo data
│   └── Procfile · requirements.txt · env.example
├── mobile/                      Flutter app
│   ├── lib/services/            api_client.dart, app_state.dart
│   ├── lib/screens/             auth, shell, floor_plan, pos, kds, inventory, shifts, manage, ai
│   ├── lib/models/ · lib/theme/
│   └── test/                    App tests
├── database/seed_database.py    Local SQLite database for local runs and tests
├── tests/                       Backend tests
├── scripts/                     run_backend and run_tests, for macOS/Linux and Windows
├── .github/workflows/           Web deploy and APK release
└── archive/                     Earlier-sprint material, not used by the current system
```

The GitHub repository also has `docs/` (working files for the project
document: diagrams and section drafts). Those are left out of source archives.

---

## 10. Known limitations

- **Delivery platforms are not connected.** ServeSync has no merchant account
  with DoorDash or Uber Eats, so both show "Not connected" and no live order can
  arrive. Dine-in ordering is unaffected. A manager can press **Send test order**
  to send a labelled test order through the same code a platform order would use.
- **Google review import needs a Google key and a real listing.** Without them
  the screen shows "Unavailable". The reviews in the demo are sample data.
- **AI text needs a key.** Without `GEMINI_API` or `ANTHROPIC_API_KEY`, or if
  the provider is busy, a built-in engine writes the summaries and answers.
- **The floor plan is kept on each device.** It starts with sample seating and
  is not shared between devices. Orders, kitchen tickets and everything else are
  shared through the API.
- **The Shifts tab's team roster and its Manager Payroll view (labor today and
  the weekly estimate) use the app's built-in demo roster.** Your own clock in
  and clock out are saved through the API. Recorded shifts, saved pay rates and
  payments are in Manage → Payroll (Administrators only).
- **Payment is recorded, not processed.** Completing an order stores the
  payment method; no card is charged.
- **The hosted system is a demo.** Its PINs are public, and the default
  `PIN_LOOKUP_SECRET` in the code is public. Set your own secret and replace
  the demo accounts before using it for anything real.
