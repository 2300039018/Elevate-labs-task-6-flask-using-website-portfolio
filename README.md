Personal Portfolio Website
Portfolio Screenshot 
A simple, responsive personal portfolio website built with Flask, HTML, and CSS. It showcases my skills, projects, and includes a contact form for inquiries.
Features

Home/About Sections: Introduction and personal bio with skills and interests.
Projects Grid: Display of featured projects (e.g., Todo App, Weather Dashboard, YouTube Data Scraping).
Contact Form: Handles submissions with client-side feedback (logs to console; extendable for email).
Responsive Design: Mobile-friendly layout with smooth navigation.
Flat Structure: All files in root for simplicity (no subfolders).

Tech Stack

Backend: Python 3, Flask 3.0.3
Frontend: HTML5, CSS3 (custom styles)
Other: JavaScript (for form feedback)

Setup & Installation

Clone/Setup Project:
Create a new folder: Elevate-labs-task6-using-flask-portfolio
Add the files: app.py, index.html, style.css

Install Dependencies:textpip install Flask==3.0.3
Generate Secret Key (for security):
In Python shell: import secrets; print(secrets.token_hex(32))
Update app.py: app.secret_key = 'your-generated-key'

Run the App:textpython app.py
Visit: http://127.0.0.1:6000/
Test: Submit the contact form—check console for logs.


Project Structure
textElevate-labs-task6-using-flask-portfolio/
├── app.py          # Flask routes and logic
├── index.html      # Main portfolio page
├── style.css       # Custom styling
└── README.md       # This file
Customization

Personalize Content: Edit index.html for bio, skills, projects.
Add Email: In app.py, replace console print with SMTP (e.g., via smtplib for Gmail).
Deploy: Push to GitHub and host on Render, Heroku, or Vercel (update app.run(host='0.0.0.0')).

About Me
Hi, I'm AVULA VISHNU PRIYA, a software engineer passionate about Python, web dev, and open-source. Connect via the form!
License
MIT License - Feel free to fork and use!
To see the output we can use the http link tp the browser:
http://127.0.0.1:9098