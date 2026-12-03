# Archive: earlier-sprint material

Nothing in this folder is needed to build, run, or test ServeSync. It is kept
as the course record of earlier sprints. The current system is in `mobile/`
(Flutter app) and `backend/` (REST API); see the README at the repository root.

| Folder | What it is | Status |
| :--- | :--- | :--- |
| `section7-submission/` | The Section 7 (user management) submission from early October 2026: the write-up (`SECTION_7.md` and the `.docx`), the packaging note (`START_HERE.md`), screenshots and query output (`evidence/`), and the test log from that time (`verification.txt`). | Historical. It describes the first design, in which logging in also clocked the employee in. The client later asked for the two to be separate, and the current system follows the client. |
| `swiftui-prototype/` | The native SwiftUI iOS prototype from Sprint 3 (`xcode/ServeSyncLocal`) with its two helper scripts. | Superseded by the Flutter app in `mobile/`, which runs on iOS, Android, and the web from one code base. `build_ios.sh` still builds the project with Xcode. `run_simulator.sh` contains paths from the machine it was written on and will need editing before it runs anywhere else. |
| `database/` | The Sprint 2 and Sprint 3 MySQL scripts (`01_schema.sql`, `02_sample_data.sql`, `02_sprint3_schema.sql`, `03_verify_demo.sql`) and the old cloud seeding script (`seed_cloud_mysql.py`). | Superseded. The API now creates its own schema and demo data on start-up (`backend/railway_full_schema.sql` plus `backend/migrations.py`). `seed_cloud_mysql.py` was written to re-run the full schema script, which drops every table first; it is kept for reference only and does not run from this location. |

Two things were removed when this folder was created because they were exact
duplicates or generated files: the loose `swift/` copies of the five Swift
source files (identical to the ones inside the Xcode project), and the
pre-built SQLite file `database/servesync_dev.db` (now created on first run by
`scripts/run_backend.sh`).
