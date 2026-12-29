# Telebase — Python / Streamlit version
# Built from the cleaned code you uploaded (the PlayStation code was a dummy).
# Same simple structure as playstation-interface/app.py, now with the
# Telebase documentary catalog instead of the calculator.
# Run locally with:  streamlit run app.py
# Deploy free via Streamlit Community Cloud from a GitHub repo
# containing app.py + requirements.txt.
import random

import streamlit as st

st.set_page_config(page_title="Telebase — Documentaries", page_icon="🎬")

CATALOG = [
    {"title": "Fear City", "year": 2020, "category": "Racketeering", "director": "Sam Hobkinson", "about": "How the FBI took on the Mafia's control of New York City."},
    {"title": "Cocaine Cowboys", "year": 2006, "category": "Racketeering", "director": "Billy Corben", "about": "Miami's cocaine trade in the 1970s and 80s, told by the people who lived it."},
    {"title": "Whitey: United States of America v. James J. Bulger", "year": 2014, "category": "Racketeering", "director": "Joe Berlinger", "about": "The rise of Boston mob boss Whitey Bulger and the case against him."},
    {"title": "Citizenfour", "year": 2014, "category": "Espionage", "director": "Laura Poitras", "about": "Edward Snowden and the NSA surveillance revelations, filmed as they happened."},
    {"title": "Zero Days", "year": 2016, "category": "Espionage", "director": "Alex Gibney", "about": "The Stuxnet cyberweapon and the hidden world of cyberwarfare."},
    {"title": "The Dissident", "year": 2020, "category": "Espionage", "director": "Bryan Fogel", "about": "The murder of Jamal Khashoggi and the questions it raised."},
    {"title": "Free Solo", "year": 2018, "category": "Sports", "director": "Jimmy Chin, Elizabeth Chai Vasarhelyi", "about": "Alex Honnold climbs El Capitan without ropes."},
    {"title": "Senna", "year": 2010, "category": "Sports", "director": "Asif Kapadia", "about": "The life and career of Formula 1 driver Ayrton Senna."},
    {"title": "The Dawn Wall", "year": 2017, "category": "Sports", "director": "Josh Lowell, Peter Mortimer", "about": "Tommy Caldwell and Kevin Jorgeson's free climb of El Capitan's Dawn Wall."},
    {"title": "The Last Dance", "year": 2020, "category": "Championship Teams", "director": "Jason Hehir", "about": "Michael Jordan and the 1990s Chicago Bulls' final championship run."},
    {"title": "Man in the Arena", "year": 2021, "category": "Championship Teams", "director": "Gotham Chopra", "about": "Tom Brady looks back on his championship career."},
    {"title": "The Fab Five", "year": 2011, "category": "Championship Teams", "director": "Jason Hehir", "about": "Michigan's 1991 Fab Five and how they changed college basketball."},
    {"title": "Amy", "year": 2015, "category": "Celebrities & Icons", "director": "Asif Kapadia", "about": "The life of Amy Winehouse, in her own words and footage."},
    {"title": "The Beatles: Get Back", "year": 2021, "category": "Celebrities & Icons", "director": "Peter Jackson", "about": "The Beatles recording Let It Be in 1969, restored from original footage."},
    {"title": "Summer of Soul", "year": 2021, "category": "Celebrities & Icons", "director": "Ahmir 'Questlove' Thompson", "about": "The 1969 Harlem Cultural Festival, unseen for 50 years."},
    {"title": "Planet Earth II", "year": 2016, "category": "Nature", "director": "David Attenborough (presenter)", "about": "Wildlife across islands, mountains, jungles, deserts, grasslands and cities."},
    {"title": "Our Planet", "year": 2019, "category": "Nature", "director": "David Attenborough (presenter)", "about": "The natural world and the changes it is facing."},
    {"title": "March of the Penguins", "year": 2005, "category": "Nature", "director": "Luc Jacquet", "about": "Emperor penguins' annual journey across Antarctica to breed."},
    {"title": "13th", "year": 2016, "category": "History", "director": "Ava DuVernay", "about": "The 13th Amendment and the history of mass incarceration in the US."},
    {"title": "Apollo 11", "year": 2019, "category": "History", "director": "Todd Douglas Miller", "about": "The first Moon landing, from restored NASA footage."},
]

CATEGORIES = ["All", "Racketeering", "Espionage", "Sports", "Championship Teams", "Celebrities & Icons", "Nature", "History"]

if "my_list" not in st.session_state:
    st.session_state.my_list = []

st.title("Telebase")
st.subheader("An interface for all documentaries")
st.write("Browse and search documentaries by category. This is the Python version, built from the cleaned code you uploaded — the PlayStation code was a dummy.")

st.divider()
st.subheader("Telebase Membership — $10/month")
st.info("One plan: Telebase Membership, $10 per month, billed monthly, cancel anytime. Full catalog, all 7 categories, Spotlight, Collections and My List. This Streamlit version presents the price only — live checkout is in the server version being built here in Muse, and Stripe there is in test mode, so no live payment yet.")
st.divider()

search = st.text_input("Search titles", "")
category = st.selectbox("Category", CATEGORIES)

if st.button("Surprise Me"):
    pick = random.choice(CATALOG)
    st.success(f"Try this: {pick['title']} ({pick['year']}) — {pick['category']}")

results = CATALOG
if category != "All":
    results = [t for t in results if t["category"] == category]
if search.strip():
    q = search.strip().lower()
    results = [t for t in results if q in t["title"].lower() or q in t["about"].lower() or q in t["director"].lower()]

st.write(f"{len(results)} title(s)")

for item in results:
    with st.expander(f"{item['title']} ({item['year']}) — {item['category']}"):
        st.write(f"**Director:** {item['director']}")
        st.write(item["about"])
        saved = item["title"] in st.session_state.my_list
        if st.button("Save to My List" if not saved else "Saved ✓", key=f"save-{item['title']}"):
            if not saved:
                st.session_state.my_list.append(item["title"])
                st.rerun()

st.divider()
st.subheader("My List")
if st.session_state.my_list:
    for title in st.session_state.my_list:
        st.write(f"- {title}")
    if st.button("Clear My List"):
        st.session_state.my_list = []
        st.rerun()
else:
    st.write("Nothing saved yet. My List here is kept in this session only — a saved, account-based My List is part of the server version.")
