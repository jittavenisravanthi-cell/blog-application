# Project Documentation: Django Blog Application

## 1. Abstract
The "DevBlog" application is a full-featured blogging platform built using the Django web framework. It allows users to register, create, edit, and delete blog posts with rich-text content. It also includes community features like comments, likes, search, and category-based filtering.

## 2. Introduction
In the modern digital age, blogging is a vital tool for personal expression and knowledge sharing. This project leverages Django's robust MVT architecture to provide a secure and scalable solution for aspiring bloggers.

## 3. System Architecture

### MVT (Model-View-Template)
- **Model:** Defines the data structure (Database Schema).
- **View:** Handles the logic and bridges the Model and Template.
- **Template:** The user interface (HTML/CSS).

### Request-Response Cycle
1. User enters a URL in the browser.
2. Django matches the URL in `urls.py`.
3. The corresponding View processes the request (fetches data from Models if needed).
4. The View renders the Template with context data.
5. The final HTML is sent back to the browser.

## 4. Database Schema
- **User:** Primary authentication model (Django Built-in).
- **Profile:** Extends User with an image and bio (One-to-One).
- **Category:** Stores blog categories.
- **Post:** Core blog data (Title, Rich-text Content, Author, Category, Likes).
- **Comment:** Feedback on posts (Post, Name, Body).

## 5. Workflow Explanation
1. **Login:** User authenticates via the `/login/` page.
2. **Create Post:** Logged-in user goes to `/post/new/`, fills the form (with CKEditor), and saves.
3. **Comment:** Any user (guest or registered) can view a post and add a comment in the detail view.
4. **Logout:** User ends the session via the dropdown menu.

## 6. Future Enhancements
- **Email Notifications:** Notify authors of new comments.
- **Post Tags:** Multi-tag system for better organization.
- **Social Login:** Integration with Google/GitHub.
- **Drafts:** Ability to save posts as drafts before publishing.

## 7. Advantages & Limitations
### Advantages:
- Highly secure (CSRF, Password hashing).
- Built-in Admin panel for easy moderation.
- SEO-friendly URL structure.
### Limitations:
- Uses SQLite (not suitable for high-traffic production without upgrading to PostgreSQL).
- Limited to basic interaction (no real-time chat).
