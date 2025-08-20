import pyautogui
import time
import pyperclip

#click on the chrome icon at coordinates (x, y)
pyautogui.click(948, 739)
time.sleep(1)

# drag the mouse from (x1, y1) to (x2, y2) to select the text 
pyautogui.moveTo(483, 165)
pyautogui.dragTo(1345, 701, duration=1.0, button='left')

# copy the selected text to the clipboard 
pyautogui.hotkey('ctrl', 'c')
time.sleep(1)

# retrieve the text from the clipboard and store it in a variable 
text = pyperclip.paste()

# print the copied text to verify 
print("Copied text:", text)