# SecureTrack - Black-box testing
# Author: Soni Pope

import unittest
import threading

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from werkzeug.serving import make_server

from src.app import create_app, db


class IncidentBrowserTestCase(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        cls.app = create_app({
            "TESTING": True,
            "SECRET_KEY": "testing-only",
            "SQLALCHEMY_DATABASE_URI": "sqlite:///:memory:"
        })

        cls.server = make_server("127.0.0.1", 5001, cls.app)
        cls.thread = threading.Thread(
            target=cls.server.serve_forever,
            daemon=True
        )
        cls.thread.start()

        options = webdriver.ChromeOptions()
        options.add_argument("--headless=new")
        options.add_argument("--window-size=1280,900")
        cls.driver = webdriver.Chrome(options=options)
        cls.driver.implicitly_wait(5)
        cls.base_url = "http://127.0.0.1:5001"

    @classmethod
    def tearDownClass(cls):
        cls.driver.quit()
        cls.server.shutdown()
        cls.thread.join()
        cls.server.server_close()

        with cls.app.app_context():
            db.session.remove()
            db.drop_all()
            db.engine.dispose()

    def test_incident_workflow(self):
        driver = self.driver

        driver.get(self.base_url + "/register")
        driver.find_element(By.NAME, "name").send_keys("Test User")
        driver.find_element(By.NAME, "email").send_keys(
            "browser@example.com"
        )
        driver.find_element(By.NAME, "password").send_keys(
            "TestPassword123"
        )
        driver.find_element(By.NAME, "confirm_password").send_keys(
            "TestPassword123"
        )
        driver.find_element(
            By.CSS_SELECTOR,
            "form:not([action]) input[type=submit]"
        ).click()

        WebDriverWait(driver, 10).until(
            lambda d: d.current_url == self.base_url + "/login"
        )
        driver.find_element(By.NAME, "email").send_keys(
            "browser@example.com"
        )
        driver.find_element(By.NAME, "password").send_keys(
            "TestPassword123"
        )
        driver.find_element(
            By.CSS_SELECTOR,
            "form:not([action]) input[type=submit]"
        ).click()

        WebDriverWait(driver, 10).until(
            lambda d: d.current_url == self.base_url + "/"
        )

        driver.get(self.base_url + "/incidents/create")
        driver.find_element(By.NAME, "title").send_keys(
            "Suspicious Login"
        )
        driver.find_element(By.NAME, "description").send_keys(
            "Multiple failed login attempts"
        )
        driver.find_element(
            By.CSS_SELECTOR,
            "form:not([action]) input[type=submit]"
        ).click()

        self.assertIn("Incident created successfully", driver.page_source)
        self.assertIn("Suspicious Login", driver.page_source)

        driver.find_element(By.LINK_TEXT, "Edit").click()
        driver.find_element(By.NAME, "title").clear()
        driver.find_element(By.NAME, "title").send_keys(
            "Updated Incident"
        )
        driver.find_element(
            By.CSS_SELECTOR,
            "form:not([action]) input[type=submit]"
        ).click()

        self.assertIn("Updated Incident", driver.page_source)

        driver.find_element(
            By.CSS_SELECTOR, "form[action$='/delete'] input[type='submit']"
        ).click()

        WebDriverWait(driver, 10).until(
            lambda d: "No incidents reported" in d.page_source
        )
        self.assertIn("No incidents reported", driver.page_source)


if __name__ == "__main__":
    unittest.main()
