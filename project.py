import cowsay
import pyttsx3


def main():
  print("--- Let's start CodeRoasting ----")
  code = input("What you wanna roast: ")


  clean = clean_code(code)
  analyze = analyze_code(clean)
  generate_roast(analyze)


def clean_code(text):
  if not text:
    return ""
  return text.strip()

def analyze_code(line):
  if len(line) == 0:
    return "empty"
  if len(line) > 50:
    return "too_long"
  if "eval(" in line:
    return "dangerous"
  if "x" in line or "temp" in line:
    return "lazy_naming"
  return "boring"

def generate_roast(roast_types):
  roasts = {
    "empty": "An empty file? Bold strategy. Nothing to fix, nothing to explain.",
    "too_long": "This line is doing a whole job by itself. Split it before it needs a promotion.",
    "dangerous": "eval()? Yeah... let's pretend I didn't see that.",
    "lazy_naming": "x, temp, data... future-you is absolutely going to hate you for this.",
    "boring": "It works. It's clean. It's also putting me to sleep.",
  }

  msg = roasts.get(roast_types, "Looks like code. Barely.")
  cowsay.cow(msg)

  # Catches the audio hardware issue safely
  try:
      engine = pyttsx3.init()
      engine.say(msg)
      engine.runAndWait()
  except Exception:
      pass

  return msg


if __name__ == "__main__":
    main()
