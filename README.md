# SocialSphere

A full-stack social media platform built with Django, SQLite, HTML, CSS, and vanilla JavaScript.

## Features
- User registration, login, and logout
- Profile editing with image upload
- Create, edit, and delete posts with images
- Likes, comments, and follow/unfollow actions
- Explore and search pages

## Run locally
1. Create and activate a virtual environment
2. Install dependencies: `pip install -r requirements.txt`
3. Run migrations: `python manage.py migrate`
4. Start the server: `python manage.py runserver`

## Project structure
- accounts/ — authentication and profile logic
- posts/ — posts, comments, likes, and follows
- templates/ — HTML templates
- static/ — CSS and JavaScript
- media/ — uploaded images
