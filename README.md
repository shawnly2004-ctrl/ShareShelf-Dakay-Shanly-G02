# ShareShelf

**Live deployment Link:** [https://shareshelf-dakay-shanly-g02.onrender.com](https://shareshelf-dakay-shanly-g02.onrender.com)

ShareShelf is a peer-to-peer lending library for everyday tools and equipment. Residents list items
they rarely use, and neighbors borrow them instead of buying new ones.

**Student:** Shanly Lariosa Dakay

**Section:** G02

**Subject:** IT317 / IM2

## Demo Accounts

Use these demonstration accounts to try the member roles. They are for testing only; do not reuse
these passwords for personal accounts.

| Role | Test login | Test password |
|---|---|---|
| Borrower | `member2@shareshelf.test` | Member@12345 |
| Lender | `member1@shareshelf.test` | Member@12345 |
| Both | `member3@shareshelf.test` | Member@12345 |

### Create an admin account

Create your own administrator account rather than using a shared admin login. Run this command
interactively in an environment configured for the database where the account should exist:

```powershell
python manage.py createsuperuser
```

For a local admin account, use the local development database. For the deployed app, use Render
Shell if available, or a controlled environment configured with the production Supabase database
variables. Confirm the target database before running the command; do not use
`--settings=config.test_settings`. Enter the password only at the interactive prompt and never
commit or share it.

## Features

- **Registration** with required account/community details, email validation, password confirmation,
  password hashing, address details, optional coordinates, and language preference.
- **Login and logout** using email, including a 15-minute lockout after five failed login attempts
  and POST-only logout.
- **Role-based dashboards** for Admin and Member, with access controls for restricted pages.
- **Profiles** where members can edit their details, manage profile photos, and view received
  ratings. Owned items are managed from the separate My Items page.
- **Admin user management** with search, filters, and account activation/deactivation.
- **Item listing** with categories, 1 to 5 photos, availability windows, editing, unlisting, and
  deletion rules.
- **Browse and search** within a member's community, with text, category, date, and distance filters.
- **Borrow requests** with availability/date validation, approval or decline, borrower cancellation,
  expiry, and limits on overlapping active requests.
- **Pickup and return confirmation** requiring confirmation from both the lender and borrower.
- **Ratings and reviews** for completed transactions, with average-rating updates and account
  flagging.
- **Notifications** for request, handoff, rating, due-date, overdue, and wishlist events.
- **Wishlists** with category or keyword matching, a 10-active-entry limit, and same-community
  notifications.

The SDD's lender/borrower/both capability is implemented as `user_type`. The separate `role` field
distinguishes Admin from Member and controls the two-dashboard design.

## Technology Stack

- **Django** for the application backend and server-rendered templates
- **PostgreSQL**, hosted on **Supabase**
- **Bootstrap 5** for the interface
- **Cloudinary** for cloud storage and delivery of profile and item photos
- **Gunicorn** as the production application server
- **WhiteNoise** for serving collected static assets
- **Render** for hosting the deployed web service

## Local Development Setup

1. Clone the repository:
   ```bash
   git clone https://github.com/shawnly2004-ctrl/ShareShelf-Dakay-Shanly-G02.git
   cd ShareShelf-Dakay-Shanly-G02
   ```
2. Create and activate a virtual environment:
   ```powershell
   python -m venv venv
   venv\Scripts\activate
   ```
3. Install dependencies:
   ```powershell
   pip install -r requirements.txt
   ```
4. Create a local environment file and configure it:
   ```powershell
   Copy-Item .env.example .env
   ```
   Keep `DEBUG=True` for local development. `.env` is ignored by Git; never commit or share it.
   When `DB_NAME`, `DB_USER`, `DB_PASSWORD`, and `DB_HOST` are set, the app uses PostgreSQL.
   With those variables unset, local development uses the SQLite fallback. Production requires
   PostgreSQL settings and does not fall back to SQLite.

### Configure Cloudinary

Profile and item photo uploads use Cloudinary. Sign in to the
[Cloudinary Console](https://console.cloudinary.com/) and open your Image and Video API product
environment. Copy the **Cloud name** and **API key** from the environment credentials. To view or
manage the API secret, open **Settings** (gear icon), select **API Keys**, then reveal or copy the
secret for the key you are using. If you do not have an account, create a Cloudinary Image and Video
API account first.

For local development, add the credentials to `.env`:

```dotenv
CLOUDINARY_CLOUD_NAME=your-cloud-name
CLOUDINARY_API_KEY=your-api-key
CLOUDINARY_API_SECRET=your-api-secret
```

For Render, set the same three values in the web service's **Environment** settings instead of
placing production credentials in a file. Keep the API secret private. If it is exposed, rotate it
in Cloudinary and update the environment variable.

### Initialize the database and run locally

Apply migrations, then create an admin account if you need one:

```powershell
python manage.py migrate
python manage.py createsuperuser
```

Start the local development server:

```powershell
python manage.py runserver
```

Open http://127.0.0.1:8000/. Do not use `runserver` for production.

## Run Tests

Run the Django tests with the isolated in-memory SQLite test settings:

```powershell
python manage.py test --settings=config.test_settings
```

This keeps test database creation and teardown local and avoids using the PostgreSQL database
configured for the application.

## Render Deployment

The production service uses Render and Supabase PostgreSQL. In the Render service's **Build &
Deploy** settings, use these commands:

**Build Command**

```sh
pip install -r requirements.txt && python manage.py collectstatic --no-input
```

**Start Command**

```sh
gunicorn config.wsgi:application --bind 0.0.0.0:$PORT
```

**Pre-deploy Command** (available on paid Render web services):

```sh
python manage.py migrate
```

Set these environment variables in Render. Use private values for credentials; never commit
production secrets:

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
The build command collects static assets for WhiteNoise. Migrations belong in the pre-deploy
command, not the recurring build or start command. If your Render plan does not include a pre-deploy
command, run `python manage.py migrate` once using Render Shell or a controlled one-off command with
the production database variables. Verify with `python manage.py migrate --check` from that same
environment. Do not run deployment migration commands with `--settings=config.test_settings`.

### Deployment Steps Followed

1. Connected the GitHub repository's `main` branch to a Render Python web service.
2. Set the Build Command to:
   ```sh
   pip install -r requirements.txt && python manage.py collectstatic --no-input
   ```
3. Set the Start Command to:
   ```sh
   gunicorn config.wsgi:application --bind 0.0.0.0:$PORT
   ```
4. Added the production Django, Supabase PostgreSQL, Cloudinary, host, and CSRF settings as Render
   environment variables. Secrets were entered in Render, not committed to the repository.
5. Applied the Django migrations to the hosted database with `python manage.py migrate` and checked
   that none remained with `python manage.py migrate --check`.
6. Deployed the service and verified the app and Cloudinary-backed photo uploads.

WhiteNoise serves collected CSS, JavaScript, and other static assets. Profile and item photos are
uploaded to Cloudinary and delivered from Cloudinary URLs, so Render's ephemeral filesystem is not
used for those uploads. Existing local or Render media files are not copied automatically; upload
them again or migrate them separately if they need to be retained.

The app currently uses in-app notifications, not outbound email. Django is configured with its
SMTP backend instead of the development console backend; configure an SMTP provider before adding
email-sending features.

## Scheduled Request Expiry

The app also expires stale requests when users visit request-related pages. To expire them without
waiting for a page visit, configure the host's scheduler to run this command every 5 minutes from
the project root:

```powershell
python manage.py expire_borrow_requests
```

For Windows Task Scheduler, use the virtual environment's `python.exe`, set the argument to
`manage.py expire_borrow_requests`, and set **Start in** to the project root. On a Linux host, a
cron entry can run the same command:

```cron
*/5 * * * * cd /path/to/ShareShelf && /path/to/venv/bin/python manage.py expire_borrow_requests
```

## Notes

- Credentials are stored in `.env`, which is excluded from version control.
- To test custom error pages locally with `DEBUG=False`, set `SERVE_MEDIA_FILES=True` and
  `SERVE_STATIC_FILES=True` in the local `.env`.
- Admins deactivate accounts instead of deleting them, preserving transaction history.
- The Django admin site is not the main admin panel; ShareShelf has its own custom Admin dashboard.
