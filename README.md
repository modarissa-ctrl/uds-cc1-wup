\# UDS Coding Camp 1 — Warm-Up Project

\## Django Polls App + User Authentication + Personal Voting History



\*\*Team Alfa\*\* · May 2026



\---



\## Project Overview



This project extends the official Django tutorial polls application with a

team-built feature: User Authentication + Personal Voting History.



After our changes, users can:

\- Register an account, log in, and log out

\- Cast votes recorded against their account

\- View their personal voting history on a "My Votes" page

\- Be prevented from voting twice on the same poll (database-level guarantee)



\---



\## Team



| # | Role | GitHub |

|---|------|--------|

| 1 | Auth Lead | — |

| 2 | Model Lead | — |

| 3 | Voting Lead | — |

| 4 | History Lead | — |

| 5 | QA / Frontend Lead | modarissa-ctrl |



\---



\## Setup Instructions



\### 1. Clone the repo

```bash

git clone https://github.com/Baquatelle/uds-cc1-wup.git

cd uds-cc1-wup

```



\### 2. Install dependencies

```bash

pip install -r requirements.txt

```



\### 3. Apply migrations

```bash

python manage.py migrate

```



\### 4. Create a superuser (for admin access)

```bash

python manage.py createsuperuser

```



\### 5. Run the server

```bash

python manage.py runserver

```



Visit `http://127.0.0.1:8000/polls/`



\---



\## Running Tests



```bash

pytest

```



\---



\## Project Structure



| File / Folder | Purpose |

|---------------|---------|

| `manage.py` | Django CLI entry point |

| `requirements.txt` | Python dependencies |

| `wup/` | Project configuration (settings, root URLs) |

| `polls/` | Main app — all feature work happens here |

| `polls/models.py` | Question, Choice, UserVote models |

| `polls/views.py` | All views |

| `polls/urls.py` | URL patterns |

| `polls/templates/polls/` | HTML templates |

| `polls/migrations/` | Database migrations (committed) |



\---



\## Branches



| Branch | Description |

|--------|-------------|

| `master` | Stable, protected |

| `feature/polls-tutorial` | Django tutorial polls app |

| `feature/base-template` | Bootstrap 5 shared layout |

| `feature/auth-views` | Login, logout, register (Person 1) |

| `feature/uservote-model` | UserVote model (Person 2) |

| `feature/secure-vote-view` | Secure vote handler (Person 3) |

| `feature/my-votes-page` | Voting history page (Person 4) |



\---



\*Team Alfa - Coding Camp 1 - Warmup Project · May 2026\*

