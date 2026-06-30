import pywhatkit
import pyautogui
import pyperclip
import time

def send_whatsapp_spam(phone_number, message, n_times):
    try:
        # Schedule the first message 1 minute from now
        current_time = time.localtime()
        hour = current_time.tm_hour
        minute = current_time.tm_min + 1
        if minute >= 60:
            minute = minute % 60
            hour = (hour + 1) % 24

        print(f"[INFO] Opening WhatsApp Web and scheduling first message at {hour:02d}:{minute:02d}...")
        pywhatkit.sendwhatmsg(phone_number, message, hour, minute, wait_time=15, tab_close=False)
        print("[INFO] Waiting for WhatsApp Web to open and send first message...")
        time.sleep(25)  # Wait for WhatsApp Web to open and send the first message

        print(f"[INFO] Sending {n_times-1} more messages...")
        for i in range(n_times - 1):  # One message already sent
            # Use pyperclip to paste instead of typing (more reliable)
            pyperclip.copy(message)
            pyautogui.hotkey('ctrl', 'v')
            time.sleep(0.5)  # Small delay before sending
            pyautogui.press("enter")
            time.sleep(1.5)  # Delay between messages to avoid rate limiting

        print("[INFO] All messages sent successfully!")
        
    except Exception as e:
        print(f"[ERROR] An error occurred: {str(e)}")
        print("[INFO] Make sure:")
        print("  1. WhatsApp Web is open and logged in")
        print("  2. The chat window is in focus")
        print("  3. PyWhatKit, PyAutoGUI, and PyPerclip are installed")
        raise

if __name__ == "__main__":
    phone = "+91xxxxxxxxxx"  # Replace with your number including country code
    msg = "Hello from python!"
    n = 10  # Number of times to send

    input("Make sure WhatsApp Web is logged in and the chat is open. Press Enter to continue...")
    send_whatsapp_spam(phone, msg, n)




