# FEEL FREE TO CHANGE THIS CODE TO YOUR NEEDS, BUT PLEASE KEEP THE CREDIT IN PLACE.
# THIS SCRIPT IS PROVIDED "AS IS" WITHOUT ANY WARRANTY, EXPRESS OR IMPLIED. USE AT YOUR OWN RISK.
# ACTIONS MADE BY THIS SCRIPT MAY VIOLATE THE TERMS OF SERVICE OF THE TARGET WEBSITE. USE RESPONSIBLY.
# THIS SCRIPT IS INTENDED FOR EDUCATIONAL PURPOSES ONLY. THE AUTHOR IS NOT RESPONSIBLE FOR ANY MISUSE OR DAMAGE CAUSED BY THIS SCRIPT.

from seleniumbase import SB
import time
import random
import os

# ADD YOUR ACCOUNTS HERE
ACCOUNT_DATA = [
    {"mail": "example@gmail.com", "pass": r"ExamplePass123"},
    {"mail": "example2@gmail.com", "pass": r"ExamplePass456"},
]

def main():
    
    with SB(uc=True, headless=False, xvfb=True, uc_cdp=True) as sb:

        for i, acc in enumerate(ACCOUNT_DATA, 1):
            print(f"\n--- [{i}/{len(ACCOUNT_DATA)}] User: {acc['mail']} ---")
            
            try:
                # open login page
                target_url = "https://example.com/login" # CHANGE THIS TO YOUR URL
                sb.uc_open_with_reconnect(target_url, 2)
                sb.maximize_window()
                
                # Intermittent
                print("   Checking for Captcha...")
                for _ in range(2):
                    #if not sb.is_text_visible("Performing security verification"):
                        #break

                    if not sb.is_element_visible("[class=\"ch-title spacer-bottom\"]"):
                        break
                    sb.uc_gui_handle_cf()
                    #sb.uc_gui_click_captcha()
                
                time.sleep(2)

                # fill data and login
                print("   Filling credentials...")
                sb.type("#log_user", acc["mail"])
                sb.type("#log_pass", acc["pass"])
                
                print("   Captcha Detected. Bypassing...")
                sb.uc_gui_handle_cf()
                time.sleep(2)
                print("   Logging in...")
                sb.uc_click('input[name="clp_login_submit"]')
                
                time.sleep(1)
                
                # bypass the built in checks
                checking_bot = True
                while (checking_bot):
                    if sb.is_text_visible("Проверяваме дали сте робот"):
                        checking_bot = True
                    else:
                        checking_bot = False
                    time.sleep(0.5)

                time.sleep(random.uniform(2,3))

                # voteing
                print("   Voting...")
                vote_selector = 'div[data-id="8924"].vote-action'
                dummy_action = 'div[data-id="8751"].vote-action'
                
                sb.slow_scroll_to(vote_selector)

                if sb.is_element_visible(vote_selector):
                    time.sleep(1)
                    sb.js_click(vote_selector)
                    time.sleep(1)
                    sb.js_click(vote_selector)
                    sb.slow_scroll_to(dummy_action)
                    print(f"   [+] SUCCESS for {acc['mail']}!")
                else:
                    print("   [!] Vote button not found.")
                    print("EXITING...")
                    exit()

                if sb.is_element_visible("[data-modal=\"accept-terms-vote\"]"):
                    sb.js_click("[data-modal=\"accept-terms-vote\"]")

                    if sb.is_element_visible(vote_selector):
                        time.sleep(1)
                        sb.js_click(vote_selector)
                        time.sleep(1)
                        sb.js_click(vote_selector)
                        sb.slow_scroll_to(dummy_action)
                    else:
                        print("   [!] Vote button not found.")
                        print("EXITING...")
                        exit()

            except Exception as e:
                print(f"   [!] Error during execution for {acc['mail']}: {e}")
                print("---------------------------------------")
                print("   [!] Failed to bypass the CAPTCHA")
                print("---------------------------------------")

            finally:
                # Cleanup
                sb.delete_all_cookies()
                time.sleep(random.randint(4, 6))

# MAIN
if __name__ == "__main__":
    print("\033[91m" + r"""
      (`-.                 .-') _     ('-.           _   .-')      ('-.      .-')    .-') _     ('-.  _  .-')   
    _(OO  )_              (  OO) )  _(  OO)         ( '.( OO )_   ( OO ).-. ( OO ). (  OO) )  _(  OO)( \( -O )  
,--(_/   ,. \ .-'),-----. /     '._(,------.         ,--.   ,--.) / . --. /(_)---\_)/     '._(,------.,------.  
\   \   /(__/( OO'  .-.  '|'--...__)|  .---'         |   `.'   |  | \-.  \ /    _ | |'--...__)|  .---'|   /`. ' 
 \   \ /   / /   |  | |  |'--.  .--'|  |             |         |.-'-'  |  |\  :` `. '--.  .--'|  |    |  /  | | 
  \   '   /, \_) |  |\|  |   |  |  (|  '--.   (`-.   |  |'.'|  | \| |_.'  | '..`''.)   |  |  (|  '--. |  |_.' | 
   \     /__)  \ |  | |  |   |  |   |  .--'  (OO  )_ |  |   |  |  |  .-.  |.-._)   \   |  |   |  .--' |  .  '.' 
    \   /       `'  '-'  '   |  |   |  `---.,------.)|  |   |  |  |  | |  |\       /   |  |   |  `---.|  |\  \  
     `-'          `-----'    `--'   `------'`------' `--'   `--'  `--' `--' `-----'    `--'   `------'`--' '--' 
THIS SCRIPT IS INTENDED FOR EDUCATIONAL PURPOSES ONLY. THE AUTHOR IS NOT RESPONSIBLE FOR ANY MISUSE OR DAMAGE CAUSED BY THIS SCRIPT.
Developer: @T1SSEC""" + "\033[0m")
    main()