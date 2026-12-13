import colorama
from colorama import Fore, Style
from textblob import TextBlob
from datetime import datetime
import sys

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

# Initialize colorama for colored output
colorama.init()

# Emojis for the start of the program
print(f"{Fore.CYAN} 🐍 Welcome to Sentiment Spy! 🐍{Style.RESET_ALL}")

user_name = input(f"{Fore.MAGENTA}Please enter your name: {Style.RESET_ALL}").strip()
if not user_name:
    user_name = "Mystery Agent"  # Fallback if user doesn't provide a name

# Store each analysis with its timestamp and TextBlob values
conversation_history = []

print(f"\n{Fore.CYAN}Hello, Agent {user_name}!")
print(f"Type a Sentence and I will analyze your sentences with TextBlob and show you the sentiment. ")
print(f"Type {Fore.YELLOW}reset{Fore.CYAN}, {Fore.YELLOW}history{Fore.CYAN}, "
    f"{Fore.YELLOW}summary{Fore.CYAN}, "
    f"or {Fore.YELLOW}exit{Fore.CYAN} to quit.{Style.RESET_ALL}\n")

while True:
    user_input = input(f"{Fore.GREEN}>> {Style.RESET_ALL}").strip()

    if not user_input:
        print(f"{Fore.RED}Please enter some text or a valid command.{Style.RESET_ALL}")
        continue

    # Check for commands
    if user_input.lower() == "exit":
        print(f"\n{Fore.BLUE} Exiting Sentiment Spy. Farewell, Agent {user_name}! 😊{Style.RESET_ALL}")
        break

    elif user_input.lower() == "reset":
        conversation_history.clear()
        print(f"{Fore.CYAN} All conversation history cleared!{Style.RESET_ALL}")
        continue

    elif user_input.lower() == "history":
        if not conversation_history:
            print(f"{Fore.YELLOW}No conversation history yet.{Style.RESET_ALL}")
        else:
            print(f"{Fore.CYAN} Conversation History:{Style.RESET_ALL}")
            for idx, entry in enumerate(conversation_history, start=1):
                if entry["sentiment_type"] == "Positive":
                    color = Fore.GREEN
                    emoji = "😊"
                elif entry["sentiment_type"] == "Negative":
                    color = Fore.RED
                    emoji = "😞"
                else:
                    color = Fore.YELLOW
                    emoji = "😐"

                print(
                    f"{idx}. [{entry['timestamp']}] {color}{emoji} {entry['text']} "
                    f"Polarity: {entry['polarity']:.2f}, "
                    f"Subjectivity: {entry['subjectivity']:.2f}, "
                    f"Confidence: {entry['confidence']:.0%}, "
                    f"{entry['sentiment_type']}{Style.RESET_ALL}"
                )
        continue

    elif user_input.lower() in ("summary", "stats"):
        if not conversation_history:
            print(f"{Fore.YELLOW}No conversation history to summarize yet.{Style.RESET_ALL}")
            continue

        count = len(conversation_history)
        average_polarity = sum(entry["polarity"] for entry in conversation_history) / count
        average_subjectivity = sum(entry["subjectivity"] for entry in conversation_history) / count
        positive_count = sum(entry["sentiment_type"] == "Positive" for entry in conversation_history)
        negative_count = sum(entry["sentiment_type"] == "Negative" for entry in conversation_history)
        neutral_count = sum(entry["sentiment_type"] == "Neutral" for entry in conversation_history)

        if average_polarity > 0.25:
            overall = "Positive"
        elif average_polarity < -0.25:
            overall = "Negative"
        else:
            overall = "Neutral"

        print(f"{Fore.CYAN} Conversation Summary:{Style.RESET_ALL}")
        print(f"Analyses: {count}")
        print(f"Overall: {overall}")
        print(f"Average polarity: {average_polarity:.2f}")
        print(f"Average subjectivity: {average_subjectivity:.2f}")
        print(f"Sentiments: {Fore.GREEN}{positive_count} positive{Style.RESET_ALL}, "
            f"{Fore.RED}{negative_count} negative{Style.RESET_ALL}, "
            f"{Fore.YELLOW}{neutral_count} neutral{Style.RESET_ALL}")
        continue

    # Analyze sentiment
    sentiment = TextBlob(user_input).sentiment
    polarity = sentiment.polarity
    subjectivity = sentiment.subjectivity
    confidence = abs(polarity)
    if polarity > 0.25:
        sentiment_type = "Positive"
        color = Fore.GREEN
        emoji = "😊"
    elif polarity < -0.25:
        sentiment_type = "Negative"
        color = Fore.RED
        emoji = "😞"
    else:
        sentiment_type = "Neutral"
        color = Fore.YELLOW
        emoji = "😐"

    # Store in history
    conversation_history.append({
        "text": user_input,
        "polarity": polarity,
        "subjectivity": subjectivity,
        "confidence": confidence,
        "sentiment_type": sentiment_type,
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
    })

    # Print result with color, emojis, and polarity
    print(f"{color}{emoji} {sentiment_type} sentiment detected! "
        f"Polarity: {polarity:.2f}, Subjectivity: {subjectivity:.2f}, "
        f"Confidence: {confidence:.0%}{Style.RESET_ALL}")