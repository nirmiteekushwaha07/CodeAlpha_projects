FitTrack

Offline-first fitness tracking app built with Python, Kivy, and SQLite.


FitTrack lets users manually record daily activity and workouts, review progress, and keep their records locally on the device.


1. Project overview


Language: Python 3

UI framework: Kivy

Database: SQLite

Android packaging: Buildozer / python-for-android

App version in build configuration: 1.0.0

Android minimum API configured: 24

Android target API configured: 34


FitTrack is designed to work offline. It does not require a Firebase account or an internet connection for normal local record keeping.


2. Features in this source version


Splash and onboarding screens

Home dashboard

Manual activity logging (category, date, steps, duration, optional calories and notes)

Workout logging and workout history

Progress summaries and charts

Activity history with filtering and sorting

Edit and delete actions for supported records

Light and dark themes

Settings, including preferred metric and notification preference

CSV export

SQLite-based local data storage


Important limitations


Automatic phone step counting is not enabled in this version. The Android sensor integration is only a future integration boundary. Step totals are entered manually.

Data is stored locally in SQLite. There is no cloud sync or Firebase backup in this version.

Notifications/settings shown in the app should not be assumed to mean that scheduled Android notifications are fully implemented; verify that feature separately before presenting it as complete.


3. Project structure

FitTrack/
├── main.py
├── requirements.txt
├── buildozer.spec
├── README.md
├── components/
│   ├── navigation.py
│   └── ui_kit.py
├── database/
│   ├── db_manager.py
│   └── models/
├── screens/
│   ├── splash_screen.py
│   ├── onboarding_screen.py
│   ├── home_screen.py
│   ├── activity_screen.py
│   ├── workout_screen.py
│   ├── progress_screen.py
│   ├── history_screen.py
│   └── settings_screen.py
├── services/
│   ├── app_state.py
│   ├── analytics_service.py
│   ├── export_service.py
│   └── step_tracker/
├── utils/
│   ├── date_utils.py
│   ├── theme.py
│   └── validators.py
├── assets/
└── tests/

The exact files in a distributed copy should be checked against this tree. Do not delete package __init__.py files.


4. Run on a Windows computer (development mode)

Requirements


Windows 10 or 11

Python 3.12 recommended

A terminal such as PowerShell

The complete FitTrack project folder


Setup

Open PowerShell in the directory that contains the FitTrack folder, then run:


py -3.12 -m venv FitTrack\.venv
FitTrack\.venv\Scripts\python.exe -m pip install --upgrade pip
FitTrack\.venv\Scripts\python.exe -m pip install -r FitTrack\requirements.txt

Start the app

cd FitTrack
.\.venv\Scripts\python.exe main.py

Kivy should open a desktop preview window. The app sets a phone-like preview size on desktop.


Run automated tests

From inside the FitTrack folder:


.\.venv\Scripts\python.exe -m pytest -v

If the command reports that pytest is missing, install the project requirements again in the same virtual environment.


5. Build an Android APK

The Android build configuration is provided in buildozer.spec. Buildozer is intended to be run from a supported Linux environment. A common Windows route is WSL2 with Ubuntu. Building an APK directly on an Android phone is not the supported workflow for this project.


Linux / Ubuntu or WSL2 outline


Install and configure WSL2 with an Ubuntu distribution if using Windows.

Install the system packages required by the current Buildozer documentation (Python development tools, compiler/build tools, Git, and the required Java/SDK build dependencies).

Install the project files inside the Linux filesystem, not in a Windows-mounted /mnt/c directory when possible.

Create and activate a Python virtual environment.

Install the Python requirements and Buildozer.

Accept Android SDK/NDK licenses when prompted during the first build.


Example commands (the exact system package list can vary by Ubuntu and Buildozer version):


cd ~/FitTrack
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python -m pip install buildozer
buildozer android debug

The first Android build can take a long time because Buildozer downloads and configures Android build tools. It also needs a stable internet connection and sufficient disk space.


If the build succeeds, Buildozer normally places the APK in the project's bin/ directory. Confirm the actual APK filename there; do not assume a filename before the build completes.


Install the APK on an Android device

After the APK has been successfully built:



Copy the generated APK to the Android device.

Open the APK on the device and follow Android's install prompts.

Only install APKs you built yourself or received from a trusted developer.


6. Database and saved data


FitTrack uses SQLite.

The app creates/opens its database in the app's private user-data directory by default.

Desktop tests can pass a temporary database path to FitTrackApp so test records do not affect a normal user database.

Clearing app data or uninstalling the app may remove locally stored records. Export important records before doing so.


7. Main code areas

Path	Responsibility
main.py	App startup, screen registration, navigation, theme application
screens/	Kivy UI screens
components/	Reusable UI components and bottom navigation
database/	SQLite connection handling and data models/repositories
services/app_state.py	Shared application state and data operations
services/analytics_service.py	Progress calculations and summaries
services/export_service.py	CSV export
services/step_tracker/	Manual tracker and future Android sensor interface
utils/theme.py	Light/dark theme definitions
utils/validators.py	Input validation
tests/	Automated tests

8. Making changes


Keep a backup or use Git before editing.


Make UI changes in the relevant file under screens/ or components/.


Make data and database changes in services/ and database/.


Add or update tests under tests/.


Run the test suite:

python -m pytest -v

Run the app on desktop.


Rebuild the Android APK after changes that affect the app.



When adding a new Python package, update requirements.txt. If Android needs that package at build time, also add a compatible dependency to buildozer.spec and verify that it is supported by python-for-android.


9. Troubleshooting

No module named kivy

Activate the project's virtual environment and install requirements:


python -m pip install -r requirements.txt

No module named pytest

python -m pip install pytest

Kivy window does not open


Check that the virtual environment is active.

Read the full terminal traceback.

Confirm that the Python version and Kivy installation are compatible with your operating system.


Android build fails


Read the first meaningful error in the Buildozer log; the last line is not always the root cause.

Check the installed Java, Buildozer, Android SDK/NDK, and Ubuntu dependencies against the current Buildozer documentation.

Try a clean build only after saving the log and understanding the error. buildozer android clean removes build output and causes a rebuild.


App opens but data seems missing

Desktop and Android installations can use different private SQLite database locations. Data entered in one installation does not automatically appear in another.


10. Current project status and verification

This README describes the source/configuration supplied with this project. It is not a claim that an Android APK has already been built or tested on a physical phone.


Before calling a release complete, verify all of the following on the actual project copy:



 App launches on desktop.

 All automated tests pass.

 Activity and workout records can be added, edited, and deleted.

 Data remains after closing and reopening the app.

 CSV export creates readable files.

 Android debug APK builds successfully.

 APK installs and launches on a physical Android device.

 Android screens, keyboard behavior, and database persistence work on-device.


11. Technology and architecture notes

FitTrack is an offline-first Python/Kivy application. SQLite is used for local persistence. Firebase/cloud synchronization is not included in this source version.



Project: FitTrack
Version configured in buildozer.spec: 1.0.0
License: Not specified in the supplied source. Add a license file before publishing or distributing the project publicly.

WORDORA — Language Learning Desktop App

WORDORA is a beginner-friendly language-learning desktop application built with Python and Tkinter. It has a soft pastel interface and provides short vocabulary lessons, flashcards, a multiple-choice quiz, simple conversation practice, and a basic progress dashboard.


Features


Home dashboard: shows total XP, day-streak value, and words learned.

Daily lesson: five starter words for the selected language, with meanings and pronunciation hints.

Flashcards: reveal the meaning and pronunciation, then move to the next card.

Quick quiz: multiple-choice vocabulary quiz with XP points.

Story mode: short practice dialogues for a café, airport, and meeting a friend.

Progress: displays learning milestones.

Languages: Korean, Spanish, French, Japanese, Hindi, and English.

Local progress file: progress is stored in wordora_progress.json in the working directory when the app saves progress.


Requirements


Python 3.9 or newer (Python 3 is recommended).

Tkinter, which is included with many standard Python installations.

No third-party Python packages are required.


Project structure

WORDORA/
├── main.py                 # Main application source code
├── README.md               # Project overview and run instructions
├── requirements.txt        # Third-party dependencies (none currently)
└── .gitignore              # Files that should not be committed

How to run

Windows


Install Python 3 from https://www.python.org/downloads/.


During installation, enable Add Python to PATH.


Open Command Prompt or PowerShell in the project folder.


Run:

python main.py
If python is not recognized, try py main.py.



macOS


Install Python 3 if it is not already installed.


Open Terminal and move into the project folder.


Run:

python3 main.py


Ubuntu / Debian Linux


Install Python and Tkinter:

sudo apt update
sudo apt install python3 python3-tk

Open a terminal in the project folder and run:

python3 main.py



WORDORA is a Tkinter desktop GUI application. It does not run as a website in a browser and this source code does not directly create an Android APK.



How to use the app


Start the app using the command above.

Choose a language from the dropdown at the top-right.

Use the left menu to open Home, Learn, Flashcards, Quick quiz, Story mode, or My progress.

In Learn, read the five words and select I've learned these words to record lesson completion.

In Flashcards, select Reveal meaning, then Next card.

In Quick quiz, select the meaning that matches the displayed word.

In My progress, review XP, learned-word totals, and milestones.


Progress data

The app reads and writes wordora_progress.json in its current working directory. The file is created when progress is saved. It contains local app progress such as XP, streak value, completed lesson identifiers, and learned-word count.


If you want to reset local progress, close the app and delete wordora_progress.json. The app will start with default progress next time.


Current scope and known limitations

This repository packages the current source as provided. A few controls are currently placeholders or simplified:



The Save button in the lesson currently displays a confirmation message; it does not maintain a persistent saved-word list.

The streak value is currently a stored display value and is not calculated from calendar dates.

Story-mode dialogue examples currently show Korean text, regardless of the language selected in the dropdown.

The app uses local JSON storage; it does not include accounts, cloud sync, or a backend service.


Upload to GitHub


Create a new repository on https://github.com/new (for example, name it WORDORA).


Extract this project ZIP.


Open a terminal in the extracted WORDORA folder.


Run these commands, replacing the URL with your own repository URL:

git init
git add .
git commit -m "Initial commit: WORDORA language learning app"
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/WORDORA.git
git push -u origin main


You can also upload the extracted files using GitHub's Add file → Upload files option in the repository page.


License

No license has been specified yet. Add a license file before allowing others to reuse, modify, or distribute the project under explicit terms.



