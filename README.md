# praetorian_crypto_solver.py
Coding Project for Praetorian Challenge
# Praetorian Crypto Challenge — Automated Solver

A Python orchestration layer for the Praetorian Crypto Challenge API. Handles JWT
authentication, rate-limit-aware request throttling, and pluggable per-level solver
functions that decouple transport from cryptanalysis.

## Why

The Praetorian Crypto Challenge is served over an HTTP API with JWT auth and a
roughly one-request-per-second rate limit. Solving levels by hand in a browser is
slow and error-prone, and the interesting engineering problem isn't the cryptanalysis
— it's building a harness that any attack can be dropped into without rewriting the
transport layer.

This project is that harness.

## Design

- **Transport / logic separation.** `solve_level(level, solver_func)` knows nothing
  about how to crack anything. It receives a `solver_func` that takes the challenge
  dict and returns a guess. Each level's attack is its own function, so a new level
  means a new solver — no changes to the harness.
- **Rate limiting in one place.** The API throttles around 1 req/sec. The sleep lives
  in the transport methods (`get_challenge`, `submit_guess`), not scattered through
  the code, so every future caller is automatically rate-safe.
- **Fail loud at the boundary.** Auth calls `raise_for_status()` — if the token is
  bad, everything downstream is garbage, so it fails immediately rather than
  producing a cascade of confusing 401s.
- **Rate-limit convention.** Praetorian's API uses the `JWT` auth scheme (not
  `Bearer`). This is the first thing to check if you get unexpected 401s.

## What works

- JWT authentication against `/api-token-auth/`
- Challenge retrieval and answer submission with structured results
- Exponential-backoff retry on transient failures
- Timestamp-based throttling instead of a blind fixed sleep
- Current-hash retrieval for submission as proof-of-work

## What's a stub

The cryptanalysis for individual levels is **not** implemented. `solver_level1_stub`
is an intentional placeholder — the harness is the deliverable, and each level's
attack is a separate problem to be dropped in one at a time. This is stated plainly
rather than faked.

## Usage

```bash
pip install requests
export PRAETORIAN_EMAIL="you@example.com"
python praetorian_crypto_solver.py
