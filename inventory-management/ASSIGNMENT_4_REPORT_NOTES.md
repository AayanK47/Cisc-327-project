# CISC-327 Assignment 4 — Group Report Notes

> Drafting aid only. Replace every bracketed item and `Pending` status with the
> actual group details and observed results before submitting the PDF. Do not
> claim a test passed until it has been run locally and against Docker.

## 1. Group information

- Member A: [partner full name]
- Member A student number: [partner student number]
- Member B: Brian [last name]
- Member B student number: [Brian's student number]
- GitHub repository: [existing group repository URL]
- Docker Hub image: [public Docker Hub repository URL]

## 2. Work allocation (Table A)

| Member | Assigned E2E tests | Test file | Branch / PR | Docker responsibility |
|---|---|---|---|---|
| Member A: [partner name] | Proposed: successful product creation; invalid supplier email | `tests/e2e/test_a4_[partner].py` | [branch and PR links] | Joint Docker configuration and independent build/run verification |
| Member B: Brian [last name] | Successful outgoing stock transaction; zero-quantity boundary case | `tests/e2e/test_a4_brian.py` | [Brian's branch and PR links] | Joint Docker configuration and independent build/run verification |

The partner's scenarios are suggestions and must be confirmed with Member A.

## 3. E2E scenarios (Table B)

| Member | User actions | Expected result | Observed result | Pass/fail |
|---|---|---|---|---|
| Brian | Add a uniquely named product with 10 units; open Transactions; submit an OUT transaction for 3 units; return to Products | The OUT transaction is listed and the product quantity changes from 10 to 7 | Pending local Playwright run | Pending |
| Brian | Add a uniquely named product with 5 units; open Transactions; select OUT; enter quantity 0; click Record | Browser form validation blocks submission; no transaction is added and quantity remains 5 | Pending local Playwright run | Pending |
| [Partner] | [Describe successful product-creation workflow] | [Expected visible result] | Pending partner run | Pending |
| [Partner] | [Describe invalid supplier-email workflow] | [Expected visible validation result] | Pending partner run | Pending |

Each test creates the product it needs through the web interface. The Brian
scenarios use unique product names and SKUs so they do not depend on records
created by other tests or earlier runs.

## 4. Docker evidence to collect

From the `inventory-management` directory, record screenshots of:

1. Successful image build: `docker build -t cisc327-a4 .`
2. Running container: `docker run --rm -p 5000:5000 cisc327-a4` (or a background container shown by `docker ps`).
3. HTTP access: open `http://127.0.0.1:5000/` in a browser and show that the application loads.
4. E2E tests against Docker: stop the local Flask server, start the container, and run `python -m pytest tests/e2e -v --headed` in a second terminal.
5. Both members independently building and running the final image.

Record the actual local and Docker test totals here:

- Local Playwright result: [number passed / number failed]
- Docker Playwright result: [number passed / number failed]
- Were the results identical? [yes/no; explain any difference and resolution]

## 5. Branches and peer review

- Brian's branch: [branch name]
- Brian's pull request: [PR URL]
- Partner review of Brian's PR: [review evidence / date]
- Partner's branch: [branch name]
- Partner's pull request: [PR URL]
- Brian's review of partner's PR: [review evidence / date]
- Confirmation that both PRs are merged into `main`: [details]

## 6. Challenge and lesson learned (draft)

A key testing challenge is that the application stores data in memory, so tests
must not rely on products or transactions created by a previous test. The E2E
tests address this by creating a uniquely named product as part of each
workflow and checking the visible state resulting from that workflow. This
reinforces that end-to-end tests should exercise complete user interactions
and remain reproducible when run independently.

## 7. Screen recording

[Insert the recording filename or link. The recording should show Playwright
interacting with the browser and the corresponding terminal test results.]
