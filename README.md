# job-skill-checker
Paste a job posting, tap the skills you have, and see how well you match. It also remembers past checks and shows which skills you are missing most often.
It will check candidates profile if they are eligible for that job or not

## Why I built it
It is a mini project before building a full-fledged job tracker app. A person can come to know if they are eligible for applying job of that specific role. If it's for them or not. Also will help HR group candidates for shortlistings

## How to run it

Install Python 3.10 or newer version.

```bash
git clone https://github.com/Aman373-Nafiz/job-skill-checker.git
cd job-skill-checker
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
fastapi dev main.py
```

On Mac or Linux, use `source venv/bin/activate` instead.
Then open http://127.0.0.1:8000.

## Run the tests

```bash
python -m pytest
```

## Endpoints & API

| Method | Address | What it does |
|---|---|---|
| GET | `/skills` | Lists the skills the app knows |
| POST | `/check` | Scores a job posting |
| GET | `/history` | Shows past checks |
| GET | `/top-missing` | Shows the most common missing skills |

## Known limitations

- It only finds skills in its own list, so the score can be wrong if a job asks for something else.
- It doesn't support names ending in symbols, such as C++ and C#.
- Everyone using the same copy shares one history.

## What I learned

The entire journey was interesting. As i had to learn and built at the same time. Initially had to start with endpoint showing "Home page is available" and still had to debug what went  wrong to completing the app full stack with selecting skills and comparing with job post how many skills matches. Had gone through 1st API check that only takes the skills or language needed for that job and compare with selected skills of candiate and comes to a result, we get to know what is score,missing or it has.

## Use of AI
In this journey i haad a AI partner Claude PRo that helped to learn and built at same time, helping me with one logic at at a time and i coded that one a taime the logics and test guided by claude.