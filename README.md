# Automated Voting Bot

A Python-based web automation script using SeleniumBase to automate login and voting actions on a target website with Cloudflare CAPTCHA bypass capabilities.

> **Note**: This project was created for fun and is unlikely to receive regular updates. Use at your own discretion.

## ⚠️ Important Disclaimer

- **Educational Purpose Only**: This script is intended for educational purposes only.
- **Terms of Service**: Actions made by this script may violate the Terms of Service of the target website. Use responsibly.
- **No Warranty**: This script is provided "AS IS" without any warranty, express or implied. Use at your own risk.
- **Author Responsibility**: The author is not responsible for any misuse or damage caused by this script.

**FEEL FREE TO CHANGE THIS CODE TO YOUR NEEDS, BUT PLEASE KEEP THE CREDIT IN PLACE.**

## Features

- Automated login with multiple accounts
- Cloudflare CAPTCHA detection and bypass
- Robot detection handling
- Safe scrolling and element interaction
- Error handling and logging
- Multi-account support

## Requirements

- Python 3.7+
- SeleniumBase

See `requirments.txt` for dependencies.

## Installation

1. Clone or download this repository
2. Install dependencies:
   ```bash
   pip install -r requirments.txt
   ```

## Configuration

Edit the `ACCOUNT_DATA` list in `main.py` to add your credentials:

```python
ACCOUNT_DATA = [
    {"mail": "your_email@gmail.com", "pass": r"YourPassword123"},
    {"mail": "your_email2@gmail.com", "pass": r"YourPassword456"},
]
```

Update the target URL in the script:

```python
target_url = "https://your-target-website.com/login"  # Change this to your URL
```

Update the CSS selectors to match your target website:

```python
vote_selector = 'div[data-id="XXXX"].vote-action'  # Update with your selector
sb.type("#log_user", acc["mail"])  # Update input selectors as needed
sb.type("#log_pass", acc["pass"])
```

## Usage

Run the script:

```bash
python main.py
```

The script will:
1. Open a browser window for each account
2. Navigate to the login page
3. Detect and bypass Cloudflare CAPTCHA if present
4. Log in with credentials
5. Handle bot detection checks
6. Perform voting actions
7. Display success/failure messages

## How It Works

1. **Browser Initialization**: Uses SeleniumBase with undetected-chromedriver (`uc=True`) to avoid detection
2. **CAPTCHA Handling**: Attempts to handle Cloudflare challenges using `uc_gui_handle_cf()`
3. **Login Process**: Fills credentials and submits login form
4. **Bot Detection**: Waits for bot verification checks to complete
5. **Voting**: Locates and clicks voting elements with proper timing
6. **Error Handling**: Catches exceptions and provides error messages

## Customization

- Adjust sleep times for different network speeds
- Modify selectors to match your target website
- Add or remove accounts as needed
- Extend functionality for additional actions

## Troubleshooting

- **CAPTCHA not bypassing**: The bypass method may need updates if the target changes
- **Selectors not found**: Inspect the website using browser developer tools (F12) and update selectors
- **Bot detection triggered**: Increase sleep times between actions
- **Connection issues**: Check your internet connection and proxy settings if used

## License & Credits

This code is provided with the understanding that modifications are allowed for personal use. Please retain credit to the original author.