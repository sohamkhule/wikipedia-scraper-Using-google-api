# import wikipedia as wiki

# print(wiki.search("Python"))
# print(wiki.suggest("Pyth"))
# print(wiki.summary("Python"))

# wiki.set_lang("fr")
# print(wiki.summary("Python"))

# wiki.set_lang("en")
# p = wiki.page("Python")

# #To get the Title
# print(p.title)

# #To get the url of the article
# print(p.url)

# #To scrape the full article
# print(p.content)

# #To get all the images in the article
# print(p.images)

# #And to get all the referals used by Wikipedia in the article
# print(p.links)




# import wikipedia as wiki
# import warnings

# warnings.filterwarnings("ignore", category=UserWarning, module='bs4')

# def get_summary(topic, lang='en'):
#     wiki.set_lang(lang)
    
#     while True:
#         try:
#             summary = wiki.summary(topic)
#             page = wiki.page(topic)
#             url = page.url
#             return summary, url
#         except wiki.exceptions.DisambiguationError as e:
#             print("\n🤖 Multiple results found:")
#             for i, option in enumerate(e.options[:5]):
#                 print(f"{i+1}. {option}")
#             choice = input("👉 Choose an option [1-5] or type exact title: ").strip()

#             if choice.isdigit() and 1 <= int(choice) <= 5:
#                 topic = e.options[int(choice) - 1]
#             else:
#                 topic = choice
#         except wiki.exceptions.PageError:
#             return "Page not found. Try another topic.", ""
#         except Exception as e:
#             return f"Something went wrong: {e}", ""


# def save_to_file(topic, summary, url):
#     filename = topic.replace(" ", "_") + ".txt"
#     with open(filename, "w", encoding="utf-8") as f:
#         f.write(f"Topic: {topic}\n")
#         f.write(f"URL: {url}\n\n")
#         f.write("Summary:\n")
#         f.write(summary)
#     print(f"\n✅ Summary saved to: {filename}")

# def chatbot():
#     print("📚 Welcome to Wikipedia Chatbot!")
#     print("Type 'exit' to quit.\n")

#     while True:
#         topic = input("🔍 Enter a topic: ")
#         if topic.lower() == 'exit':
#             print("👋 Goodbye!")
#             break

#         lang = input("🌐 Choose language (en = English, fr = French): ").strip().lower()
#         if lang not in ['en', 'fr']:
#             print("⚠️ Invalid language. Defaulting to English.")
#             lang = 'en'

#         summary, url = get_summary(topic, lang)

#         # Handle disambiguation
#         if url == "disambiguation":
#             print("\n🤖 Multiple results found:")
#             for i, option in enumerate(summary[:5]):
#                 print(f"{i+1}. {option}")
#             choice = input("👉 Choose an option [1-5] or type exact title: ").strip()

#             # User selects by number
#             if choice.isdigit() and 1 <= int(choice) <= 5:
#                 topic = summary[int(choice)-1]
#             else:
#                 topic = choice

#             summary, url = get_summary(topic, lang)

#         print("\n📄 Summary:\n")
#         if isinstance(summary, str):
#             print(summary[:1000] + ('...' if len(summary) > 1000 else ''))
#         else:
#             print("⚠️ Unable to fetch summary.")

#         if url and url != "disambiguation":
#             print(f"\n🔗 URL: {url}")

#             save = input("\n💾 Save this summary to a file? (yes/no): ").strip().lower()
#             if save in ['yes', 'y']:
#                 save_to_file(topic, summary, url)
#         print("\n" + "-"*50 + "\n")

# # Run it
# chatbot()

import requests
import wikipedia as wiki
import os

# 🔑 API credentials
API_KEY = "AIzaSyDHZsL_k7GuLb8Z9u7ISjSo_7rDiXz8NBA"
CSE_ID = "c76427d3bb16046e1"

# 🌐 Google Search via Custom Search API for Wikipedia pages
def google_search_wikipedia(query):
    if not API_KEY or not CSE_ID:
        print("❌ Missing API_KEY or CSE_ID. Please update your credentials.")
        return []

    print("🔎 Searching Google (Wikipedia only)...")
    url = f"https://www.googleapis.com/customsearch/v1?q={query}+site:en.wikipedia.org&key={API_KEY}&cx={CSE_ID}"

    try:
        response = requests.get(url)
        response.raise_for_status()
        data = response.json()
        results = data.get("items", [])
        return results[:3]  # return top 3 results
    except requests.exceptions.RequestException as e:
        print(f"❌ Network error: {e}")
        return []
    except Exception as e:
        print(f"❌ Unexpected error: {e}")
        return []

# 📚 Get summary from Wikipedia
def get_wikipedia_summary(title):
    try:
        return wiki.summary(title, auto_suggest=False)
    except wiki.exceptions.DisambiguationError as e:
        return f"⚠️ Disambiguation error. Try one of:\n- " + "\n- ".join(e.options[:5])
    except wiki.exceptions.PageError:
        return "❌ Wikipedia page not found."
    except Exception as e:
        return f"❌ Error fetching summary: {e}"

# 💾 Save summary to file
def save_summary(title, url, summary):
    os.makedirs("summaries", exist_ok=True)
    filename = os.path.join("summaries", f"{title.replace(' ', '_')}.txt")
    try:
        with open(filename, "w", encoding="utf-8") as f:
            f.write(f"Title: {title}\n")
            f.write(f"URL: {url}\n\n")
            f.write("Summary:\n")
            f.write(summary)
        print(f"✅ Summary saved as: {filename}")
    except Exception as e:
        print(f"❌ Failed to save file: {e}")

# 🤖 Wikipedia Chatbot
def chatbot():
    print("\n🤖 Welcome to the Smart Wikipedia Chatbot!")
    print("🔹 Enter a topic to search on Wikipedia")
    print("🔹 Type 'exit' to quit or 'help' for help\n")

    wiki.set_lang("en")

    while True:
        query = input("🔍 Your Query: ").strip()
        if query.lower() == "exit":
            print("👋 Goodbye!")
            break
        if query.lower() == "help":
            print("🆘 Help:\n- Enter a topic (e.g., Python, India, AI)\n- Type 'exit' to quit\n")
            continue
        if not query:
            print("⚠️ Please enter a valid search term.")
            continue

        results = google_search_wikipedia(query)
        if not results:
            print("❌ No results found.")
            continue

        for i, res in enumerate(results):
            title = res["title"].split(" - ")[0]
            link = res["link"]

            print(f"\n📄 Result {i+1}: {title}")
            print(f"🔗 URL: {link}")

            if i == 0:
                summary = get_wikipedia_summary(title)
                if summary.startswith("❌") or summary.startswith("⚠️"):
                    print(summary)
                    break

                print("\n📚 Summary Preview:\n")
                print(summary[:1000] + ("..." if len(summary) > 1000 else ""))

                save = input("\n💾 Do you want to save this summary? (yes/no): ").strip().lower()
                if save in ['yes', 'y']:
                    save_summary(title, link, summary)

        print("\n" + "-" * 60 + "\n")

# 🚀 Start Chatbot
if __name__ == "__main__":
    chatbot()


