What is the purpose of virtual env?
We can isolate package dependecny based on the project.
Sai - Two - Project1 - Selenium 3
            Project2 - Selenium 4

Project Folder:
    UI:
        PageObjects:
            WE can write page web locators and methods
            We can have a basepage where we can write methods on top off selenium
            We can write reusable code and easy maintaince
        Helpers:
            We can have methods depends on the features / modules
        Utilities:
            We can have methods that will perform utility item.
            ex: s = "msn python"
            I want to convert current date to strf
        Tests:
            We are going to write testcases
        TestData:
    
    Create Virtualenv using python
    cmd: python -m venv new_venv
    ./new_venv/Scripts/Activate

    Install packages:
    cmd : pip install -r requirements.txt