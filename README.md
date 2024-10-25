# Academic-List

Academic's List is a Django-based web application that allows academic users to find local businesses and services, and share their thoughts and experiences about the businesses with others.

## Features

New in the town and don't know about the businesses in your local area? You've come to the right place!

- Find businesses and services located in your local town like restaurants, home Improvement, and grocery, etc.
- Sharing your thoughts about the businesses by posting reviews.
- Get recommendations based on your interests and location.

## Dependencies

Below are the libraries and packages that can be downloaded and installed to run the project.

- First, make sure to download and install Python if it's not already installed in your environment (`https://www.python.org/downloads/`).
- Then, make sure to install Django if not installed already.
  - `pip install django`
- Install the pyotp library for handling Two-Factor Authentication (2FA).
  - `pip install pyotp`

## Installing and Running the project Repository

1. Clone the repository: `git clone git@github.com:uofm-capstone/fall2024_campus_connectors.git`
2. Navigate to the project directory: `cd fall2024_campus_connectors/AcademicList`
3. Install dependencies: `pip install -r requirements.txt`
4. Setup virtual enviromnment: `python3 -m venv myworld`
5. Enter the virtual environment: `source myworld/bin/activate`
6. Install additional dependencies if needed: `pip install python-decouple`
                                              `pip install pyotp`
                                              `pip install Pillow`
                                              `pip install django-seed`
                                              `pip install django-widget-tweaks`
7. Run database migrations: `python manage.py migrate`
8. Run the server: `python manage.py runserver`

## Usage

After running the server, navigate to `localhost:8000` in your web browser. This will take you to the website's homepage. To be able to fully utilize the web app simply sign up to create your account.  

## Contribution
Fall 2024:
- Samantha Carillo - (`https://github.com/scarrillo49`)
- Alexander Fiodorov - (`https://github.com/alexfiodorov02`)
- Christian Kennedy - (`https://github.com/ChristianJKennedy`)
- Sarawut Manthongkham - (`https://github.com/Manthongkham`)

Original team:
- Amer Awad (`https://github.com/YalkoMalko`)
- Ali Zamin (`https://github.com/ali101298`)
- Suayeb Ahmed (`https://github.com/suayebahmed`)
- Anas Zaheer (`https://github.com/anasmeer786`)

## Contact

For further information please contact at <academicslist901@gmail.com>
