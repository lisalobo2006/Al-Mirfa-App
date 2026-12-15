# The Al Mirfa App
### Explore. Collect. Discover.

**An integrated digital tourism and visitor intelligence platform for Al Mirfa, Abu Dhabi, United Arab Emirates.**

The Al Mirfa App is a tourism innovation prototype designed to enhance visitor experiences, encourage engagement with local businesses and support data-driven tourism development.

The platform combines curated tourism journeys, an interactive digital explorer passport, QR-based stamp collection, a reward redemption system and an administrative analytics dashboard within one connected ecosystem.

---

## 1. Project Introduction

Al Mirfa offers a diverse range of tourism experiences, including coastal relaxation, traditional fishing, mangrove exploration, marine heritage and desert adventures.

The Al Mirfa App aims to make these experiences more accessible, engaging and discoverable through a centralised digital platform.

The application serves three primary stakeholder groups:

- **Tourists:** Discover attractions, explore curated journeys, collect digital stamps and earn rewards.
- **Local businesses:** Engage visitors through rewards and verify customer redemptions.
- **Tourism authorities:** Monitor visitor engagement, attraction popularity and reward performance through an analytics dashboard.

---

## 2. Problem Statement

Tourism destinations such as Al Mirfa have opportunities to improve visitor engagement, attraction discoverability and the integration of tourism information.

The project addresses the following potential challenges:

- Fragmented information about tourism attractions and activities.
- Limited awareness of lesser-known tourism experiences.
- Lack of interactive incentives encouraging visitors to explore multiple attractions.
- Limited integration between tourists and local businesses.
- Lack of centralised visitor activity and reward redemption analytics.
- Limited data availability for future tourism planning and predictive analysis.

These challenges form the basis of the proposed solution and require further validation through stakeholder research.

---

## 3. Proposed Solution

The Al Mirfa App introduces a connected tourism ecosystem consisting of three interfaces:

Platform and its Target Purpose- 
Customer App: Tourists and residents to Discover journeys, collect stamps and earn rewards 
Vendor Portal: Local businesses to Verify and approve reward redemptions 
Admin Analytics Dashboard: Tourism authorities and administrators to Monitor tourism activity and generate analytical reports 

All three interfaces are connected to a shared MySQL database, enabling visitor interactions to be recorded and transformed into meaningful tourism insights.

---

## 4. Project Objectives

- Improve the discoverability of tourism attractions in Al Mirfa.
- Provide structured yet flexible tourism experiences.
- Encourage exploration through digital gamification.
- Increase opportunities for local business engagement.
- Enable controlled and traceable reward redemption.
- Collect structured tourism activity data.
- Support evidence-based tourism planning.
- Establish a foundation for future predictive analytics and personalised tourism recommendations.

---

## 5. Five Curated Tourism Journeys

The application offers five curated tourism journeys covering different visitor interests.

Journey and Description-

Port-to-Plate: Explore Al Mirfa's fishing heritage, visit the port and fish market, and enjoy a sea-to-table experience. Price AED 150 
Al Mugheirah Bay Adventure: Discover mangroves, water sports and outdoor adventure activities. Price AED 180
Coastal Relaxation: Enjoy peaceful beaches, local cafes, camping and stargazing. Price AED 120
Marine & Pearl Heritage: Discover marine ecosystems, traditional pearl harvesting and local pearl sellers. Price AED 350
Desert & Camel Adventure: Experience traditional camel riding, desert camping and scenic desert landscapes. Price AED 250

Visitors can follow a curated journey or explore individual checkpoints independently.

The application includes 16 tourism checkpoints, each associated with a digital stamp and an example reward.

**Note:** Journey prices, activities and rewards are proposed prototype offerings and remain subject to participating partner confirmation.

---

## 6. Customer Application

The Customer App provides an interactive tourism experience through a responsive web interface.

### Account Management

- Personal explorer account registration.
- Password-protected authentication.
- Personalised explorer passport.
- Persistent login configured for seven days.
- Server-side storage of visitor activity.

### Journey Exploration

- Five curated tourism journeys.
- Journey-specific photographs.
- Attraction descriptions.
- Estimated journey prices.
- Individual checkpoint information.
- Journey completion progress indicators.
- Flexible independent attraction exploration.

### Digital Explorer Passport

- Personalised digital passport.
- Sixteen collectible checkpoint stamps.
- QR-based stamp collection.
- Visual distinction between collected and uncollected stamps.
- Daily passport renewal based on UAE calendar dates.
- Prevention of duplicate stamp collection at the same checkpoint on the same day.
- Preservation of historical visit records.

### QR Code Validation

- Camera-based QR scanning.
- QR image upload as an alternative scanning method.
- Database-backed checkpoint validation.
- Incorrect QR code detection.
- Wrong checkpoint detection when a specific attraction is selected.
- Successful stamp collection notifications.
- Duplicate collection notifications.

### Reward Wallet

Rewards are organised into four categories:

Status and Description

Available: Earned rewards ready for redemption 
Pending: Rewards awaiting vendor approval 
Redeemed: Rewards successfully approved by a vendor 
Locked: Rewards that have not yet been earned 

Additional reward features include:

- Individual checkpoint rewards.
- Journey completion rewards.
- Explorer milestone rewards.
- Eight-digit numeric redemption vouchers.
- Ten-minute voucher validity.
- Vendor-confirmed redemption.
- Historical reward records.
- Prevention of repeated redemption of the same reward.

---

## 7. Vendor Portal

The Vendor Portal provides a dedicated interface for participating local businesses, such as restaurants, cafes and activity providers.

### Features

- Password-protected vendor access.
- Numeric voucher verification.
- Customer reward identification.
- Reward approval and redemption.
- Voucher expiry validation.
- Duplicate redemption prevention.
- Synchronisation with the customer's reward wallet.
- Database-backed redemption records.

### Redemption Workflow

1. A visitor earns a reward by collecting a stamp or completing an eligible milestone.
2. The visitor selects the reward from the reward wallet.
3. The application generates an eight-digit redemption number.
4. The visitor presents the number to the participating business.
5. The vendor enters the number into the Vendor Portal.
6. The system verifies the voucher and reward.
7. The vendor approves the redemption.
8. The reward is marked as redeemed in the database and customer wallet.

The Vendor Portal and Customer App share the same Flask backend while providing separate user interfaces.

---

## 8. Admin Analytics Dashboard

The Admin Analytics Dashboard transforms recorded visitor activity into structured tourism intelligence.

It is designed for tourism administrators, business analysts, researchers and decision-makers.

### Key Performance Indicators

- Registered explorers.
- Login events.
- Total checkpoint stamps.
- Unique active explorers.
- Repeat explorers.
- Average stamps per active explorer.
- Rewards unlocked.
- Rewards redeemed.
- Unredeemed rewards.
- Reward redemption rate.
- Completed daily journeys.

### Analytics and Visualisations

- Attraction popularity.
- Daily tourism activity.
- Monthly tourism activity.
- Journey completion statistics.
- Reward performance.
- Visitor engagement.
- Unique visitors by attraction.
- Tourism opportunities based on attractions with no recorded activity.

### Reporting Period Filters

Administrators can select:

- All time.
- Today.
- Last seven days.
- Last thirty days.
- Custom date range.

### Report Export Functionality

The dashboard supports three export formats.

Contents and Users-

Excel (.xlsx): Analytics workbook, dashboard overview, charts and detailed worksheets for Business analysts and tourism researchers
CSV (.csv): Structured aggregated tourism data for Data analysts, developers and data scientists
PDF (.pdf): Formatted tourism intelligence report, charts and statistical tables for Management, tourism authorities and stakeholders

All reports are generated using the selected reporting period and available MySQL records.

The Excel and CSV exports provide a foundation for further analysis using Python, Power BI, Tableau and other analytical tools.

---

## 9. Technical Architecture

The platform follows a shared-database architecture with three stakeholder interfaces.

    CUSTOMER APPLICATION       VENDOR PORTAL
           |                        |
           +-----------+------------+
                       |
               Python / Flask
                   app.py
                 Port 5000
                       |
                       |
                MySQL Database
                   al_mirfa
                       |
                       |
              admin_dashboard.py
                 Port 5001
                       |
              ADMIN ANALYTICS
                 DASHBOARD

### Architecture Components

Component and Responsibility-

Customer frontend: Journey exploration, passport, scanning and rewards
Flask application: Authentication, checkpoint validation and reward management
Vendor Portal: Voucher verification and reward approval
MySQL database: Persistent storage of application records
Admin Flask application: Analytics processing and report generation
Reporting modules: Excel, CSV and PDF exports

The Customer App and Vendor Portal operate through `app.py`, while the Admin Analytics Dashboard operates through `admin_dashboard.py`.

Both applications communicate with the same MySQL database.

---

## 10. Technologies Used


Python: Backend development and analytics processing 
Flask: Web application framework 
HTML5: Frontend structure 
CSS3: Responsive interface design 
JavaScript: Interactive frontend functionality 
MySQL: Relational database management 
MySQL Workbench: Database administration and SQL analysis 
MySQL Connector/Python: Python-to-MySQL connectivity 
python-dotenv: Environment variable management
Werkzeug: Password hashing and web utilities
qrcode: Checkpoint QR code generation
Pillow: Image processing
HTML5-QRCode: Camera and image-based QR scanning
XlsxWriter: Excel workbook and chart generation
openpyxl: Excel-related processing and compatibility
ReportLab: PDF report generation 
Python CSV module: CSV report generation
GitHub: Source code hosting and version control
Visual Studio Code: Development environment

---

## 11. Database Structure

**Database name:** `al_mirfa`

The relational database contains six primary tables.

Table and Purpose 

users: Stores explorer accounts and password hashes 
login_history: Records user login activity 
checkpoints: Stores attraction information and checkpoint QR tokens 
visits: Records checkpoint stamp collection and visit dates 
rewards: Stores unlocked rewards and redemption history 
vouchers: Stores numeric redemption vouchers and expiry information 

### Database Relationships

- One user can have multiple login records.
- One user can collect multiple checkpoint stamps.
- One checkpoint can be visited by multiple users.
- One user can earn multiple rewards.
- Redemption vouchers are associated with specific user rewards and reward dates.

### Data Integrity

The database supports:

- User-specific visitor records.
- Daily checkpoint collection.
- Daily reward eligibility.
- Reward redemption tracking.
- Voucher expiry tracking.
- Historical tourism analytics.

The database records QR interactions rather than independently verified physical visits.

---

## 12. Project Folder Structure

    Al-Mirfa-App/
    |
    |-- qr_codes/
    |-- static/
    |   |-- images/
    |   |-- index.html
    |   |-- manifest.json
    |
    |-- app.py
    |-- admin_dashboard.py
    |-- catalog.json
    |-- setup.py
    |-- schema.sql
    |-- daily_upgrade.sql
    |-- voucher_upgrade.sql
    |-- analytics.sql
    |-- al_mirfa_setup.sql
    |-- requirements.txt
    |-- .env.example
    |-- .gitignore
    |-- README.md
    

### Main Files

File and Description

app.py: Customer application and Vendor Portal backend 
admin_dashboard.py: Administrative analytics and report generation 
static/index.html: Customer application interface 
catalog.json: Journey and checkpoint information 
setup.py: Checkpoint seeding and QR code generation 
schema.sql: Original database schema 
daily_upgrade.sql: Daily passport and reward database upgrade 
voucher_upgrade.sql: Numeric voucher database upgrade 
al_mirfa_setup.sql: Final database export for prototype installation 
analytics.sql: SQL queries for tourism analysis 
requirements.txt: Python dependencies 
.env.example: Environment configuration template 
README.md: Project documentation and installation guide 

---

## 13. Installation Instructions

### Prerequisites

Install the following software:

- Python 3.10 or later, subject to dependency compatibility.
- MySQL Server.
- MySQL Workbench.
- A modern web browser.
- Visual Studio Code or another code editor.

An internet connection is required for the QR scanner library loaded through a CDN.

### Step 1 — Download the Project

Clone or download this GitHub repository.

Extract the files if downloaded as a ZIP and open the application folder in Visual Studio Code.

### Step 2 — Configure the MySQL Database

Open MySQL Workbench using an administrator account.

**Recommended installation method:**

Import or execute `al_mirfa_setup.sql`.

This file should contain the final database structure, checkpoint records and fictional prototype testing data.

The final database export already incorporates the daily passport and voucher database upgrades.

Do not execute the older migration scripts again after importing the final database export.

**Alternative installation method:**

If the final database export is unavailable, execute the following SQL files in order:

1. `schema.sql`
2. `daily_upgrade.sql`
3. `voucher_upgrade.sql`

Use the alternative method only for a fresh database.

### Step 3 — Create a Dedicated Database Account

Execute the following SQL commands as a MySQL administrator.

Replace the example password with a unique password.

    CREATE USER 'mirfa_app'@'localhost'
    IDENTIFIED BY 'your_unique_password';

    GRANT SELECT, INSERT, UPDATE
    ON al_mirfa.*
    TO 'mirfa_app'@'localhost';

If the account already exists, configure its password and permissions instead of creating it again.

The application uses a dedicated database account rather than the MySQL root account.

### Step 4 — Create a Python Virtual Environment

Open a terminal inside the application folder.

For Windows:

    python -m venv .venv
    .venv\Scripts\activate

Using a virtual environment helps prevent dependency conflicts with other Python projects.

### Step 5 — Install Python Dependencies

Run:

    python -m pip install -r requirements.txt

The requirements file includes the dependencies for the Customer App, Vendor Portal, Admin Dashboard and reporting functionality.

### Step 6 — Configure Environment Variables

Copy `.env.example` to a new file named `.env`.

Configure the following values:

    DB_HOST=localhost
    DB_USER=mirfa_app
    DB_PASSWORD=your_database_password
    APP_SECRET=your_random_secret
    COOKIE_SECURE=0
    VENDOR_PASSWORD=your_private_vendor_password
    ADMIN_PASSWORD=your_private_admin_password

Generate a random application secret using:

    python -c "import secrets; print(secrets.token_hex(32))"

Copy the generated value into `APP_SECRET`.

The vendor and administrator passwords must contain at least 12 characters.

Never upload the actual `.env` file to GitHub.

### Step 7 — Configure Checkpoint QR Codes

If the final database export contains the checkpoint records and their matching QR tokens, retain the existing `qr_codes` folder.

If using a fresh database created through the original schema and migration scripts, run:

    python setup.py

This seeds the checkpoint records and generates the 16 checkpoint QR images.

Existing QR images must match the tokens stored in the database. Do not regenerate or replace working checkpoint tokens unnecessarily.

### Step 8 — Start the Customer App and Vendor Portal

Open the first terminal and run:

    python app.py

Open the Customer App:

http://127.0.0.1:5000

Open the Vendor Portal:

http://127.0.0.1:5000/vendor

Vendor username:

    vendor

Use the vendor password configured in `.env`.

### Step 9 — Start the Admin Analytics Dashboard

Open a second terminal inside the same application folder.

Activate the virtual environment if necessary and run:

    python admin_dashboard.py

Open:

http://127.0.0.1:5001

Administrator username:

    admin

Use the administrator password configured in `.env`.

Keep both Python terminals running while using all three interfaces.

---

## 14. Application Links

Platform and Local URL 

Customer App: http://127.0.0.1:5000 
Vendor Portal: http://127.0.0.1:5000/vendor 
Admin Analytics Dashboard: http://127.0.0.1:5001

These are local development URLs and require the application to be running on the user's computer.

They are not publicly hosted application links.

---

## 15. Application Screenshots

The following screenshots demonstrate the main application interfaces.

### Customer Application

- Account registration and login.
- Journey selection.
- Journey descriptions and pricing.
- Digital Explorer Passport.
- QR scanning.
- Incorrect checkpoint validation.
- Successful stamp collection.
- Reward wallet.
- Numeric redemption voucher.

### Vendor Portal

- Vendor authentication.
- Voucher verification.
- Reward approval.

### Admin Analytics Dashboard

- Key performance indicators.
- Attraction popularity.
- Tourism opportunities.
- Journey completion statistics.
- Reward performance.
- Visitor engagement.
- Downloadable analytical reports.

Screenshots can be found in the `screenshots/` directory once added to the repository.

---

## 16. Demonstration Video

**The Al Mirfa App — Explore. Collect. Discover.**

The demonstration video presents:

- The tourism problem.
- The proposed digital solution.
- The five curated journeys.
- The digital explorer passport.
- QR-based stamp collection.
- The reward redemption workflow.
- The Vendor Portal.
- The Admin Analytics Dashboard.
- The reporting functionality.
- The technical architecture.
- Future development opportunities.

**Video link:** To be added after uploading the final demonstration video.

---

## 17. Prototype Testing and Validation

The application has undergone functional prototype testing to evaluate its main features.

Test Case and Status 

Account registration and authentication-
MySQL database connectivity: Passed 
Valid QR code recognition: Passed 
Incorrect QR code rejection: Passed 
Wrong checkpoint rejection: Passed 
Duplicate daily stamp detection: Passed 
Reward unlocking: Passed 
Numeric voucher generation: Passed 
Vendor reward approval: Passed 
Individual reward redemption: Passed 
Journey completion recording: Passed 
Admin Dashboard data retrieval: Passed 
Excel report generation: Passed 
CSV report generation: Passed 
PDF report generation: Passed 
Seven-day cookie expiry configuration: Verified 


### Prototype Analytics Evidence

An example report generated during developer testing recorded:

Metric and Recorded Result 

Registered explorers: 1 
Checkpoint stamps: 6 
Rewards unlocked: 7 
Rewards redeemed: 7 
Completed daily journeys: 1 
Reward redemption rate: 100% 

These figures represent controlled prototype testing using sample data. They do not represent real-world tourism adoption or commercial performance.

Historical test records should be checked for completeness before conducting further analytical research.

### Real User Testing

Independent user testing is intended to evaluate:

- Ease of navigation.
- Journey information clarity.
- QR scanning usability.
- Digital passport engagement.
- Reward redemption experience.
- Overall satisfaction.
- Suggested improvements.

Written feedback and testing evidence will be added to the `user_testing/` directory after collection.

No independent user feedback results are claimed until the testing has been completed and documented.

---

## 18. Expected Impact

### For Tourists

- Improved awareness of tourism attractions.
- More engaging and interactive exploration.
- Flexible journey planning.
- Incentives to discover additional attractions.

### For Local Businesses

- Increased opportunities for visitor engagement.
- Structured reward redemption.
- Potential support for customer acquisition and repeat visits.
- Greater visibility within curated tourism experiences.

### For Tourism Authorities

- Centralised tourism activity monitoring.
- Identification of popular and underexplored attractions.
- Improved understanding of visitor engagement.
- Structured data for tourism planning and future research.

These are intended benefits that require real-world pilot testing to validate.

---

## 19. Future Scope

The current platform establishes a foundation for further tourism innovation.

### Predictive Analytics

With sufficient representative historical data, future development could include:

- Tourism demand forecasting.
- Seasonal visitor activity prediction.
- Attraction popularity forecasting.
- Reward redemption probability estimation.
- Repeat visitor prediction.
- Visitor segmentation and behavioural analysis.
- Identification of emerging tourism trends.

### Personalised Recommendations

- Journey recommendations based on visitor preferences.
- Suggested attractions based on previous activity.
- Personalised reward recommendations.
- Interest-based tourism itineraries.

### Business Integration

- Individual vendor accounts.
- Vendor-specific reward management.
- Business performance dashboards.
- Real-time partner offers.
- Booking and reservation integration.

### Application Expansion

- Public cloud deployment.
- Enhanced mobile application experience.
- Multilingual support.
- Interactive maps and navigation.
- Accessibility improvements.
- Expansion to additional tourism destinations across Al Dhafra.

### Advanced Analytics

- Power BI and Tableau integration.
- Automated analytical reporting.
- Machine learning model development.
- Tourism performance monitoring.
- Data-driven marketing recommendations.

Predictive analytics and machine learning are proposed future enhancements and are not implemented in the current prototype.

---

## 20. Project Limitations

The Al Mirfa App is currently a functional hackathon prototype rather than a production-ready commercial platform.

Current limitations include:

- The application operates through local development servers.
- Static QR codes can be copied and do not independently prove physical presence.
- Camera scanning depends on browser permissions and secure browser contexts.
- The QR scanner library requires an internet connection.
- No offline scanning functionality is currently implemented.
- No GPS-based checkpoint verification is implemented.
- No email verification or password reset functionality is implemented.
- No production-grade rate limiting is implemented.
- Vendor authentication currently uses a shared prototype credential.
- Tourism prices and rewards require official partner confirmation.
- The current dataset is limited to prototype testing activity.
- Independent user testing and commercial impact validation are not yet complete.
- Predictive analytics requires sufficient representative historical data.
- The platform requires further security, scalability and privacy testing before public deployment.

---

## 21. Security and Privacy

The prototype incorporates:

- Password hashing.
- Environment-based configuration.
- Dedicated database credentials.
- User-specific activity records.
- Password-protected vendor and administrator access.
- HttpOnly session cookies.
- SameSite cookie protection.
- Numeric voucher expiry.
- Duplicate redemption controls.
- Aggregated administrative reporting.

### Deployment Considerations

Before public deployment:

- Use HTTPS.
- Set `COOKIE_SECURE=1`.
- Deploy through a production WSGI server.
- Keep MySQL inaccessible from the public internet.
- Implement stronger vendor identity and access controls.
- Introduce production-grade rate limiting.
- Conduct security and privacy assessments.
- Obtain appropriate consent for personal data collection.
- Replace prototype credentials and QR tokens where necessary.

Never expose Flask's development server publicly.

For mobile testing, remember that `localhost` on a phone refers to the phone itself, not the development computer.

---

## 22. Project Status

**Current stage:** Functional hackathon prototype.

The project demonstrates an integrated tourism ecosystem connecting visitor exploration, digital gamification, local business engagement and tourism intelligence.

The next stage involves independent usability testing, stakeholder validation, secure deployment and the development of advanced analytical capabilities.

---

# The Al Mirfa App

**Explore. Collect. Discover.**

Connecting tourists, local businesses and tourism authorities through a smarter and more engaging tourism experience.
