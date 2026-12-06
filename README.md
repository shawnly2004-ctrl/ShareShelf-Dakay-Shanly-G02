# ShareShelf

A peer-to-peer lending library for everyday tools and equipment. Residents list items they rarely use, and neighbors borrow them instead of buying new ones.

**Student:** Shanly Lariosa Dakay
**Section:** G02
**Subject:** IT317 / IM2

## Tech Stack

- Django (backend and frontend via Django templates)
- PostgreSQL hosted on Supabase
- Bootstrap 5

## Features

- **Registration** with validation (required fields, email format, unique email, password confirmation) and hashed passwords
- **Login / Logout** using email as the username, with error messages for invalid credentials
- **Role-based dashboards** for Admin and Member, with URL access control so one role cannot open the other's pages
- **User profile** where members view and edit their own details and profile photo
- **Manage Users** (Admin only) with search, filters, and activate/deactivate
- **Item Listing** for lenders, including categories, 1 to 5 photos, availability windows, editing, unlisting, and deletion rules
- **Browse and Search** for items in the user's community, filtered by category and item name
- **Borrow Requests** with date and availability validation, owner approval or decline, borrower cancellation, expiry, and active-request limits
- **Pickup/Return Confirmation** with two-party handoff confirmation and status transitions
- **Ratings and Reviews** with completed-transaction eligibility, average recalculation, and account flagging
- **Notifications** with request, handoff, rating, due-date, overdue, and wishlist alerts
- **Wishlist** entries with category or keyword matching, the 10-active-entry limit, and same-community alerts

The SDD's lender/borrower/both role is implemented as `user_type`. The separate `role` field identifies Admin versus Member accounts and supports the two-dashboard design.

## User Roles

| Role | Access |
|---|---|
| Admin | Admin dashboard, Manage Users, own profile |
| Member | Member dashboard, own profile. Registers as Lender, Borrower, or Both |

## Setup

1. Clone the repository
   ```bash
   git clone https://github.com/shawnly2004-ctrl/ShareShelf-Dakay-Shanly-G02.git
   cd ShareShelf-Dakay-Shanly-G02
   ```
2. Create and activate a virtual environment
   ```bash
   python -m venv venv
   venv\Scripts\activate
   ```
3. Install dependencies
   ```bash
   pip install -r requirements.txt
   ```
4. Copy `.env.example` to `.env` in the project root, then replace the placeholder values with your private Django and Supabase credentials. PowerShell:
   ```powershell
   Copy-Item .env.example .env
   ```
   Keep `DEBUG=True` only for local development. `.env` is ignored by Git; never commit or share it.
   When all `DB_NAME`, `DB_USER`, `DB_PASSWORD`, and `DB_HOST` values are set, the app uses
   PostgreSQL. To use the local SQLite fallback instead, leave those variables unset in `.env`;
   with `DEBUG=False`, missing PostgreSQL settings cause a configuration error rather than a fallback.
   Profile and item photo uploads use Cloudinary. To get the credentials, sign in to the
   [Cloudinary Console](https://console.cloudinary.com/) and open your Image and Video API product
   environment. Copy the **Cloud name** and **API key** shown in the environment credentials. To
   view or manage the API secret, open **Settings** (gear icon) and choose **API Keys**, then reveal
   or copy the secret for the key you are using. The console layout may change, but these values are
   available from the product environment's credentials and API Keys settings. If you do not have
   an account yet, create a Cloudinary Image and Video API account first.

   For local uploads, put the values in the project-root `.env` using these variable names:
   ```dotenv
   CLOUDINARY_CLOUD_NAME=your-cloud-name
   CLOUDINARY_API_KEY=your-api-key
   CLOUDINARY_API_SECRET=your-api-secret
   ```
   In Render, add the same three variables under the web service's **Environment** settings instead
   of putting production credentials in a file. Keep the API secret private: do not commit `.env`,
   expose the secret in client-side code, or share it in screenshots or chat. If a secret is exposed,
   rotate it in Cloudinary and update the environment variable.
   To serve local media files and static assets while testing custom error pages with
   `DEBUG=False`, set `SERVE_MEDIA_FILES=True` and `SERVE_STATIC_FILES=True` in your local `.env`.
   Profile and item photos use Cloudinary when uploaded. Run `python manage.py collectstatic` to
   populate `STATIC_ROOT` for production hosting.
   For deployment, set `ALLOWED_HOSTS` to the hostnames serving the application.
5. Run migrations and create an admin account
   ```bash
   python manage.py migrate
   python manage.py createsuperuser
   ```
6. Start the server
   ```bash
   python manage.py runserver
   ```
   Open http://127.0.0.1:8000/

## Render deployment

The project is configured for a Render Python web service using Supabase PostgreSQL.
Do not use Django's development server in production.

In the Render service settings, use:

- **Build command:** `pip install -r requirements.txt && python manage.py collectstatic --no-input`
- **Start command:** `gunicorn config.wsgi:application --bind 0.0.0.0:$PORT`
- **Pre-deploy command:** `python manage.py migrate` (available for paid web services)

Set these environment variables in Render's dashboard; do not commit production values:

| Variable | Value |
|---|---|
| `DEBUG` | `False` |
| `SECRET_KEY` | Generate a private value in Render |
| `ALLOWED_HOSTS` | Your Render hostname, e.g. `your-service.onrender.com` |
| `CSRF_TRUSTED_ORIGINS` | Full origin, e.g. `https://your-service.onrender.com` |
| `SECURE_SSL_REDIRECT` | `True` |
| `SESSION_COOKIE_SECURE` | `True` |
| `CSRF_COOKIE_SECURE` | `True` |
| `SECURE_HSTS_SECONDS` | Keep `0` until HTTPS is confirmed; enable HSTS afterwards |
| `SERVE_STATIC_FILES` | `False` or unset |
| `CLOUDINARY_CLOUD_NAME` | Cloudinary cloud name |
| `CLOUDINARY_API_KEY` | Cloudinary API key |
| `CLOUDINARY_API_SECRET` | Cloudinary API secret |
| `DB_NAME` | Supabase database name |
| `DB_USER` | Supabase database user |
| `DB_PASSWORD` | Supabase database password |
| `DB_HOST` | Supabase host |
| `DB_PORT` | Supabase port |

Use the connection details from the Supabase project and keep the database password private.
The app currently uses in-app notifications, not outbound email. Django is configured with its
SMTP backend instead of the development console backend; configure an SMTP provider before adding
email-sending features.
The build command collects static assets for WhiteNoise; migrations belong in the pre-deploy
command, not the build command. Render only provides a pre-deploy command on paid web services.
If your plan does not include it, run `python manage.py migrate` once using an available Render
Shell or a controlled one-off command from an environment configured with the production database
variables. Do not leave migrations in the recurring build or start command. To verify the hosted
database has no pending migrations, run `python manage.py migrate --check` from that same
environment. Do not run these commands with `--settings=config.test_settings`.

WhiteNoise serves collected CSS, JavaScript, and other static assets. Profile and item photos are
uploaded to Cloudinary and delivered from Cloudinary URLs, so Render's ephemeral filesystem is not
used for those uploads. Existing local or Render media files are not copied automatically; upload
them again or migrate them separately if they need to be retained.

## Running tests

Run the Django tests with the isolated in-memory SQLite test settings:

```powershell
python manage.py test --settings=config.test_settings
```

This keeps test database creation and teardown local and avoids using the PostgreSQL
database configured for the application.

## Scheduled request expiry

The app also expires stale requests when users visit request-related pages. To expire them
without waiting for a page visit, configure the host's scheduler to run this command every
5 minutes from the project root:

```powershell
python manage.py expire_borrow_requests
```

For Windows Task Scheduler, use the virtual environment's `python.exe`, set the argument
to `manage.py expire_borrow_requests`, and set **Start in** to the project root. On a
Linux host, a cron entry can run the same command:

```cron
*/5 * * * * cd /path/to/ShareShelf && /path/to/venv/bin/python manage.py expire_borrow_requests
```

## Notes

- Credentials are stored in `.env`, which is excluded from version control.
- Admins deactivate accounts instead of deleting them, to preserve transaction history for later features.
- The Django admin site is not used as the main admin panel. The system has its own custom Admin dashboard.