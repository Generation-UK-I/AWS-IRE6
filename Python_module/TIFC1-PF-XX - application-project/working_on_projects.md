# Git & GitHub: A Beginner's Guide to Team Projects

## Introduction

When working on a team project, you need a way to share code, keep track of changes, and avoid overwriting each other's work.

Git is a version control system that tracks changes to files and allows you to return to previous versions.

GitHub is an online platform that hosts Git **repositories**, allowing multiple people to collaborate on the same project.

### The Basic Workflow

1. Clone the shared project onto your computer.
1. Makes your changes to the project.
1. Commit your changes using Git.
1. Push your changes to GitHub.
1. Colleagues pull your changes into their local version.
1. Colleagues push their own changes into the repository.

### Getting started

1. Install and configure Git - Check whether Git is installed with `git --version` (you should have it installed already)
2. Get access to the project - One member of the team should create a repository on GitHub and invite the other team members as collaborators.

    The repository is the central location where the team's project is stored.

3. Clone the repository - Find the repository on GitHub and select the green Code button and copy the HTTPS URL.

    In your terminal, navigate to the directory where you want to store the project and run:

```sh
git clone https://github.com/USERNAME/REPOSITORY.git
```

This downloads a copy of the project onto your computer, navigate into the project directory in your terminal.

## Working on the Project

You now all have a shared **main branch** for your project.

- Each team member should be assigned a different function in your `main.py` file.
- They edit their function and commit their changes.
- They push their changes to GitHub.
- Other learners pull the latest changes.

Once your project grows into different modules:

- Split the project into multiple Python files.
- Assign different modules to different learners.
- Continue using the same basic pull, commit and push workflow.
- Introduce merging when integrating independently developed work.

The workflow would look like this:

Learner A:

```sh
git add .
git commit -m "Add customer function"
git push origin main
```

Learner B:

```sh
git add .
git commit -m "Add product function"

# Retrieve and integrate changes from GitHub
git pull origin main

# Upload the combined result
git push origin main
```

Establish a rule that only one learner pushes at a time, and everyone pulls before beginning their next contribution.

>NOTE: Direct collaboration on main is acceptable in a controlled learning environment, but isn't a good long-term team workflow.
