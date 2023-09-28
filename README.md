Project Title: ivolunteers
Video Demo URL: https://youtu.be/4PZsY2ZuTH8
Description:

ivolunteers is a web app that allows students looking to do charity work easily link up with charities that need help.

There is a homepage, a page for organisations, and one for students. To access the organisation or student page, one has to create an account (and specify the account type) and then log in. In terms of features, there's a register + login/log out feature, session feature, listing feature, as well as a search feature.

This site allows charity organisations (beneficiaries) to post short listings on the site, which includes a description of the kind of help needed,
location, commitment duration etc. One should leave a contact address in the description field so as to allow students to contact you. These information are then processed and stored in a sqlite3 database.
It allows beneficiaries to de-llist their listings once they don't need help anymore, or to re-list old listings if the need arises.

As a student, one can see all active listings by all organisations. There's also a search bar that allows student to search for keywords in the description, so as to narrow down the list of organisations to volunteer at based on one's interests.

I used a bootstrap template for the aesthetics of the sites, and implemented the logic behind the site using python and sqlite3. The website is hosted using the FLASK module.

I used some of the code (in particular those relating to sessions) from week 9 in order to help me implement the session feature of the web app.

Explanation of files:
- flask session folder (for flask related files)
- static (for my external CSS file that i downloaded from bootstrap)
- templates (all my HTML files)
- app.py (the main file where the python code lies)
- ivolunteers.db (the database, which contains 2 tables, for the project)
- requirements.txt (the list of python libraries i used for this project)

why i wanted to create this project:
back in secondary school i did a similar project on creating a volunteering site. However, back then i only had limited knowledge of HTML, and did not know any python or sql! Hence I only did the HTML aspect of the project, whilst my friends did the rest. I wanted to challenge myself and see whether I can create a similar project, this time all by myself, after doing CS50. 