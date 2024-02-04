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

1. Clone the repository: `git clone https://github.com/YALKO-Hub/academics-list.git`
3. Navigate to the project directory: `cd academics-list`
4. By using an IDE of your choice, open the project file on your IDE and create a `.env` file in the project root folder, and inside the file, add `AcademicList = "password"` (the "password" value needs to be replaced with actual one, which should be obtained from the site owner.).
5. Run the make migration command: `python manage.py makemigrations`
6. Then, run the migrations command: `python manage.py migrate`
7. Lastly, run the server: `python manage.py runserver`

## Usage

After running the server, navigate to `localhost:8000` in your web browser. This will take you to the website's homepage. To be able to fully utilize the web app simply sign up to create your account.  

## Contribution

- Amer Awad (`https://github.com/YalkoMalko`)
- Ali Zamin (`https://github.com/ali101298`)
- Suayeb Ahmed (`https://github.com/suayebahmed`)
- Anas Zaheer (`https://github.com/anasmeer786`)

## Contact

For further information please contact at <academicslist901@gmail.com>
