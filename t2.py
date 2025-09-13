from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

# CONFIG
URL = "http://127.0.0.1:5500/public/index.html"  # Update to your frontend URL
CHROMEDRIVER_PATH = "C:\\Users\\NARSIMHA\\Downloads\\chromedriver-win64\\chromedriver-win64\\chromedriver.exe"  # <-- Replace with your actual path

TEST_USERS = [
    
     {"email": "adhil@gmail.com", "password": "486957"},
     {"email": "anurag@gmail.com", "password": "babys"},
      {"email": "nithi@gmail.com", "password": "abc999"},
      {"email": "dhanush@gmail.com", "password": "Black@14"},
      {"email": "saddest@gmail.com", "password": "Rafale"},
     {"email": "indra@gmail.com", "password": "YELLOW"},
     {"email": "indra.com", "password": "BLUE"},
     {"email": "melvin@gmail.com", "password": "GREEN"},
     {"email": "ram@gmail.com", "password": "g"},
     {"email": "abhi@gmail.com", "password": "happy"},
     {"email": "caracel@gmail.com", "password": "meet"},
     {"email": "cougar@gmail.com", "password": "abhi"},
     {"email": "narasimha@gmail.com", "password": "ledhu"},
     {"email": "puma@gmail.com", "password": "puma"},
     
]

def run_test():
    # Setup Chrome WebDriver
    service = Service(CHROMEDRIVER_PATH)
    options = webdriver.ChromeOptions()
    options.add_experimental_option("detach", True)  # Keeps browser open after script ends (optional)
    driver = webdriver.Chrome(service=service, options=options)
    wait = WebDriverWait(driver, 10)

    try:
        for user in TEST_USERS:
            print(f"\n🔍 Testing login for: {user['email']}")
            driver.get(URL)

            # Wait for login inputs
            wait.until(EC.presence_of_element_located((By.ID, "email-input")))

            email_input = driver.find_element(By.ID, "email-input")
            password_input = driver.find_element(By.ID, "password-input")
            email_input.clear()
            password_input.clear()
            email_input.send_keys(user["email"])
            password_input.send_keys(user["password"])

            # Click login
            login_btn = driver.find_element(By.CLASS_NAME, "verify-btn")
            login_btn.click()

            # Wait for potential redirection
            time.sleep(4)
            body_text = driver.find_element(By.TAG_NAME, "body").text.lower()

            if "already voted" in body_text:
                print("✅ Already voted screen shown correctly.")
            elif "voting app" in body_text:
                print("🗳️ Voting page loaded. Attempting to vote...")

               
                block = wait.until(EC.presence_of_element_located((By.XPATH, "//div[contains(text(),'NOTA')]")))
                block.click()

                vote_button = driver.find_element(By.CLASS_NAME, "vote-btn")
                vote_button.click()

                time.sleep(6)
                body_text = driver.find_element(By.TAG_NAME, "body").text.lower()
                if "already voted" in body_text:
                    print("🎉 Vote submitted successfully!")
                else:
                    print("⚠️ Vote submission failed or not redirected.")

            elif "login to vote" in body_text:
                print("❌ Invalid login credentials.")
            else:
                print("⚠️ Unexpected page content or layout.")

            # Clear session/local storage
            driver.delete_all_cookies()
            driver.execute_script("window.localStorage.clear();")
            driver.execute_script("window.sessionStorage.clear();")
            time.sleep(1)

    finally:
        driver.quit()

if __name__ == "__main__":
    run_test()
