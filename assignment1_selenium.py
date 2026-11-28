from time import sleep
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import Select, WebDriverWait

# set up driver for firefox
options = webdriver.FirefoxOptions()
options.add_argument("--disable-blink-features=AutomationControlled")
options.add_argument("-headless")
options.add_argument(
    "user-agent=Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) "
    "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/122.0.0.0 Safari/537.36"
)

driver = None
wait = None


def start_driver():
    """Start a fresh browser session (each test quits its own when done)."""
    global driver, wait
    if driver is not None:
        try:
            driver.quit()
        except Exception:
            pass
    driver = webdriver.Firefox(options=options)
    wait = WebDriverWait(driver, 15)

URL = "http://13.185.76.222:3000"

### TEST SCRIPTS ###

# test booking an appointment on the website
def test_booking():
    start_driver()
    try:
        driver.maximize_window()
        driver.get(URL)

        # 1. wait for booking link to load
        booking_entry = wait.until(
            EC.element_to_be_clickable((By.CSS_SELECTOR, "a[href='/book']"))
        )
        print("Booking link is clickable.")

        # 2. click on booking link
        booking_entry.click()
        print("Clicked on booking link.")

        # 3. wait for policy to load
        wait.until(
            EC.presence_of_element_located(
                (By.CSS_SELECTOR, "div.min-h-screen.gradient-book")
            )
        )
        print("Booking page loaded.")

        # 4. click on acrylic button
        acrylic_button_entry = wait.until(
            EC.element_to_be_clickable((By.XPATH, "//button[contains(@class, 'jost') and normalize-space(.)='Acrylic']"))
        )
        acrylic_button_entry.click()
        print("clicked on acrylic")

        # Scroll incrementally 
        for _ in range(2):
            driver.execute_script("window.scrollBy(0, 200);")
            sleep(1)

        # 5. click on fill button
        fill_button_entry = wait.until(
            EC.element_to_be_clickable((By.XPATH, "//button[contains(@class, 'jost') and normalize-space(.)='Fill']"))
        )
        fill_button_entry.click()
        print("clicked on fill")

        # Scroll incrementally 
        for _ in range(2):
            driver.execute_script("window.scrollBy(0, 200);")
            sleep(1)

        # 6. click onlong button
        long_button_entry = wait.until(
            EC.element_to_be_clickable((By.XPATH, "//button[contains(@class, 'jost') and normalize-space(.)='Long']"))
        )
        long_button_entry.click()
        print("clicked on long")

        # Scroll incrementally 
        for _ in range(2):
            driver.execute_script("window.scrollBy(0, 200);")
            sleep(1)

        # 7. click on tier 3 button
        tier_3_button_entry = wait.until(
            EC.element_to_be_clickable((By.XPATH, "//button[contains(@class, 'jost')]//span[contains(text(), 'Tier 3 (+$20)')]"))
        )
        tier_3_button_entry.click()
        print("clicked on tier 3")

        # Scroll incrementally 
        for _ in range(2):
            driver.execute_script("window.scrollBy(0, 200);")
            sleep(1)

        # 8. type test message in optional text area
        optional_text_area_entry = wait.until(
            EC.presence_of_element_located((By.XPATH, "//textarea[contains(@class, 'jost')]"))
        )
        optional_text_area_entry.send_keys("Test message 519")
        print("Typed test message in optional text area")

        # Scroll incrementally 
        for _ in range(2):
            driver.execute_script("window.scrollBy(0, 200);")
            sleep(1)

        # 9. select a date 
        date_entry = wait.until(
            EC.element_to_be_clickable((By.XPATH, "//div[contains(@class, 'mb-4')]//div[contains(@class, 'grid')]//button[15]"))
        )
        date_entry.click()
        print("Selected a date")

        # Scroll incrementally 
        for _ in range(1):
            driver.execute_script("window.scrollBy(0, 200);")
            sleep(1)  

        # 9. select a time slot 
        time_slot_entry = wait.until(
            EC.presence_of_element_located((By.XPATH, "//select[contains(@class, 'jost')]"))
        )
        Select(time_slot_entry).select_by_index(1)
        print("Selected a time slot")

        # Scroll incrementally 
        for _ in range(2):
            driver.execute_script("window.scrollBy(0, 200);")
            sleep(1)

        # 10. enter full name
        full_name_entry = wait.until(
            EC.presence_of_element_located((By.XPATH, "//input[contains(@class, 'jost') and @placeholder='full name']"))
        )
        full_name_entry.send_keys("first last")
        print("Entered full name")

        sleep(1)

        # 11. enter email
        email_entry = wait.until(
            EC.presence_of_element_located((By.XPATH, "//input[contains(@class, 'jost') and @placeholder='email address']"))
        )
        email_entry.send_keys("ensf519.devops.admin@gmail.com")
        print("Entered email")

        # Scroll incrementally 
        for _ in range(2):
            driver.execute_script("window.scrollBy(0, 200);")
            sleep(1)

        # 12. enter phone number
        phone_number_entry = wait.until(
            EC.presence_of_element_located((By.XPATH, "//input[contains(@class, 'jost') and @placeholder='phone number']"))
        )
        phone_number_entry.send_keys("1234567890")
        print("Entered phone number")

        sleep(1)

        print("[debug] installing fetch interceptor")
        # 13. install fetch interceptor BEFORE submitting, so it sees the /api/bookings response
        driver.execute_script("""
        const origFetch = window.fetch;
        window.__booking = null;
        window.fetch = async (...args) => {
            const res = await origFetch(...args);
            if (String(args[0]).includes('/api/bookings')) {
            res.clone().json().then(d => { window.__booking = d.booking; });
            }
            return res;
        };
        """)

        # 14. book appointment
        book_appointment_entry = wait.until(
            EC.element_to_be_clickable((By.XPATH, "//button[contains(@class, 'jost') and text()='book appointment']"))
        )
        book_appointment_entry.click()
        print("[debug] clicked book appointment")

        booking_info = WebDriverWait(driver, 20).until(
            lambda d: d.execute_script("return window.__booking;")
        )
        print(f"[debug] booking_info = {booking_info!r}")
        print("finalized booking appointment")
        sleep(3)

        return booking_info['id']  # Return the booking ID for further tests


    except Exception as e:
        import traceback
        print(f"test_booking failed: {type(e).__name__}: {e}")
        traceback.print_exc()
        driver.quit()
        return None

# test rescheduling an appointment on the website (need to have an existing appointment to reschedule)
def test_reschedule(booking_id):
    start_driver()
    try:
        driver.maximize_window()
        driver.get(URL + "/manage")

        # 1. enter email
        email_entry = wait.until(
            EC.presence_of_element_located((By.XPATH, "//input[contains(@class, 'jost') and @placeholder='the email you booked with']"))
        )
        email_entry.send_keys("ensf519.devops.admin@gmail.com")
        print("Entered email")

        sleep(2)

        # 2. enter booking id
        booking_id_entry = wait.until(
            EC.presence_of_element_located((By.XPATH, "//input[contains(@class, 'jost') and @placeholder='from your confirmation email']"))
        )
        booking_id_entry.send_keys(str(booking_id))
        print("Entered booking id")

        sleep(2)

        # 3. find appointment
        find_booking_entry = wait.until(
            EC.element_to_be_clickable((By.XPATH, "//button[contains(@class, 'jost') and text()='find booking']"))
        )
        find_booking_entry.click()
        print("found booking")

        sleep(5)

        # 4. click on reschedule button
        reschedule_entry = wait.until(
            EC.element_to_be_clickable((By.XPATH, "//button[contains(@class, 'jost') and text()='reschedule']"))
        )
        reschedule_entry.click()
        print("clicked on reschedule button")

        # Scroll incrementally 
        for _ in range(2):
            driver.execute_script("window.scrollBy(0, 200);")
            sleep(1)

        # 5. select a new date
        date_entry = wait.until(
            EC.element_to_be_clickable((By.XPATH, "//div[contains(@class, 'mb-4')]//div[contains(@class, 'grid')]//button[6]"))
        )
        date_entry.click()
        print("Selected a date")

        # Scroll incrementally 
        for _ in range(2):
            driver.execute_script("window.scrollBy(0, 200);")
            sleep(1)
        
        # 6. select new time slot
        time_slot_entry = wait.until(
            EC.presence_of_element_located((By.XPATH, "//select[contains(@class, 'jost')]"))
        )
        Select(time_slot_entry).select_by_index(1)
        print("Selected a time slot")

        sleep(1)

        # 7. type test message in optional text area
        optional_text_area_entry = wait.until(
            EC.presence_of_element_located((By.XPATH, "//textarea[contains(@class, 'jost')]"))
        )
        optional_text_area_entry.send_keys("SORRY FOR RESCHEDULING")
        print("Typed test message in optional text area")

        # 8. finalize rescheduling
        confirm_reschedule_entry = wait.until(
            EC.element_to_be_clickable((By.XPATH, "//button[contains(@class, 'jost') and text()='confirm reschedule']"))
        )
        confirm_reschedule_entry.click()
        print("Confirmed rescheduling")

        sleep(5)
    except Exception as e:
        import traceback
        print(f"test_booking failed: {type(e).__name__}: {e}")
        traceback.print_exc()
        driver.quit()
        return None


def test_cancel(booking_id):
    start_driver()
    try:
        driver.maximize_window()
        driver.get(URL + "/manage")

        # 1. enter email
        email_entry = wait.until(
            EC.presence_of_element_located((By.XPATH, "//input[contains(@class, 'jost') and @placeholder='the email you booked with']"))
        )
        email_entry.send_keys("ensf519.devops.admin@gmail.com")
        print("Entered email")

        sleep(2)

        # 2. enter booking id
        booking_id_entry = wait.until(
            EC.presence_of_element_located((By.XPATH, "//input[contains(@class, 'jost') and @placeholder='from your confirmation email']"))
        )
        booking_id_entry.send_keys(str(booking_id))
        print("Entered booking id")

        sleep(2)

        # 3. find appointment
        find_booking_entry = wait.until(
            EC.element_to_be_clickable((By.XPATH, "//button[contains(@class, 'jost') and text()='find booking']"))
        )
        find_booking_entry.click()
        print("found booking")

        sleep(5)

        # 4. click on cancel button
        cancel_entry = wait.until(
            EC.element_to_be_clickable((By.XPATH, "//button[contains(@class, 'jost') and text()='cancel']"))
        )
        cancel_entry.click()
        print("clicked on cancel button")

        # Scroll incrementally 
        for _ in range(2):
            driver.execute_script("window.scrollBy(0, 200);")
            sleep(1)

        # 5. type test message in optional text area
        optional_text_area_entry = wait.until(
            EC.presence_of_element_located((By.XPATH, "//textarea[contains(@class, 'jost')]"))
        )
        optional_text_area_entry.send_keys("SORRY FOR CANCELLING")
        print("Typed test message in optional text area")

        sleep(2)

        # 6. click on confirm cancel button
        confirm_cancel_entry = wait.until(
            EC.element_to_be_clickable((By.XPATH, "//button[contains(@class, 'jost') and text()='confirm cancel']"))
        )
        confirm_cancel_entry.click()
        print("clicked on confirm cancel button")

        sleep(5)                
    except Exception as e:
        import traceback
        print(f"test_booking failed: {type(e).__name__}: {e}")
        traceback.print_exc()
        driver.quit()
        return None

# tests accessing the policy page of the website
def test_policy():
    start_driver()
    try:
        driver.maximize_window()
        driver.get(URL)

        # 1. wait for policy link to load
        policy_entry = wait.until(
            EC.element_to_be_clickable((By.CSS_SELECTOR, "a[href='/policy']"))
        )
        print("Policy link is clickable.")

        # 2. click on policy link
        policy_entry.click()
        print("Clicked on policy link.")

        # 3. wait for policy to load
        wait.until(
            EC.presence_of_element_located(
                (By.CSS_SELECTOR, "div.min-h-screen.gradient-policy")
            )
        )
        print("Policy page loaded.")

        # 4. click link to instagram page
        instagram_entry = wait.until(
            EC.element_to_be_clickable((By.CSS_SELECTOR, "a[href='https://www.instagram.com/bababui.nails']"))
        )
        instagram_entry.click()
        print("Clicked on instagram link.")

        # Scroll incrementally 
        for _ in range(6):
            driver.execute_script("window.scrollBy(0, 200);")
            sleep(1)
    except Exception as e:
        import traceback
        print(f"test_booking failed: {type(e).__name__}: {e}")
        traceback.print_exc()
        driver.quit()
        return None

# tests accessing the pricing page of the website
def test_pricing():
    start_driver()
    try:
        driver.maximize_window()
        driver.get(URL)

        # 1. wait for pricing link to load
        pricing_entry = wait.until(
            EC.element_to_be_clickable((By.CSS_SELECTOR, "a[href='/pricing']"))
        )
        print("Pricing link is clickable.")

        # 2. click on pricing link
        pricing_entry.click()
        print("Clicked on pricing link.")

        # 3. wait for pricing to load
        wait.until(
            EC.presence_of_element_located(
                (By.CSS_SELECTOR, "div.min-h-screen.gradient-pricing")
            )
        )
        print("Pricing page loaded.")

        # 4. click link to instagram page
        instagram_entry = wait.until(
            EC.element_to_be_clickable((By.CSS_SELECTOR, "a[href='https://www.instagram.com/bababui.nails']"))
        )
        instagram_entry.click()
        print("Clicked on instagram link.")

        # Scroll incrementally to trigger lazy loading of product items
        for _ in range(6):
            driver.execute_script("window.scrollBy(0, 200);")
            sleep(1)

    except Exception as e:
        import traceback
        print(f"test_booking failed: {type(e).__name__}: {e}")
        traceback.print_exc()
        driver.quit()
        return None

# tests accessing the gallery page of the website
def test_gallery():
    start_driver()
    try:
        driver.maximize_window()
        driver.get(URL)

        # 1. wait for gallery link to load
        gallery_entry = wait.until(
            EC.element_to_be_clickable((By.CSS_SELECTOR, "a[href='/gallery']"))
        )
        print("Gallery link is clickable.")

        # 2. click on gallery link
        gallery_entry.click()
        print("Clicked on gallery link.")

        # 3. wait for gallery to load
        wait.until(
            EC.presence_of_element_located(
                (By.CSS_SELECTOR, "div.min-h-screen.gradient-gallery")
            )
        )
        print("Gallery page loaded.")

        # Scroll incrementally to trigger lazy loading of product items
        for _ in range(6):
            driver.execute_script("window.scrollBy(0, 200);")
            sleep(1)

        # 4. check if gallery images loaded
        gallery_containers = driver.find_elements(
            By.XPATH,
            "//div[contains(@class, 'overflow-hidden') and contains(@class, 'rounded-xl')]"
        )

        if len(gallery_containers) > 0:
            print(f"Found {len(gallery_containers)} gallery images.")
        else:
            raise Exception("No gallery images found.")
        print("Gallery images loaded successfully.")
    except Exception as e:
        import traceback
        print(f"test_booking failed: {type(e).__name__}: {e}")
        traceback.print_exc()
        driver.quit()
        return None

if __name__ == "__main__":
    book_id = test_booking()
    test_reschedule(book_id)
    test_cancel(book_id)
    test_policy()
    test_pricing()
    test_gallery()
    print(f"all tests completed.")
