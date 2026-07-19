# main.py

import time
from priority_agent import PriorityAgent
import mock_db
from sample_tickets import SAMPLE_TICKETS


def print_header():
    print("=" * 80)
    print("🚀 SMARTASSIST AI - CUSTOMER SUPPORT TICKET PRIORITIZATION")
    print("=" * 80)


def process_tickets():
    # Initialize mock database
    mock_db.init_db(seed=True)

    # Create AI agent
    agent = PriorityAgent(n_workers=4)

    print(f"\nSubmitting {len(SAMPLE_TICKETS)} tickets...\n")

    start = time.perf_counter()

    # Submit all tickets
    futures = []
    for user_id, ticket in SAMPLE_TICKETS:
        futures.append(agent.submit(user_id, ticket))

    # Collect results
    results = []
    for future in futures:
        result = future.result()
        results.append(result)

    end = time.perf_counter()

    print("=" * 80)
    print("FINAL RESULTS")
    print("=" * 80)

    for r in results:
        print(f"""
Ticket ID      : {r.ticket_id}
User ID        : {r.user_id}
Priority       : {r.priority}
Category       : {r.category}
Sentiment      : {r.sentiment}
Assigned Team  : {r.team}
Confidence     : {r.confidence:.2f}
Status         : {r.status}
------------------------------------------------------------
""")

    print(f"\nProcessed {len(results)} tickets in {end - start:.2f} seconds.")

    # Save to database
    mock_db.save_results(results)

    print("\nResults saved successfully.")


def main():
    print_header()
    process_tickets()


if __name__ == "__main__":
    main()