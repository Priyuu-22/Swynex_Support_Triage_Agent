from tools import (
    get_ticket,
    search_tickets,
    recommend_action
)


def display_ticket(ticket):
    if ticket is None:
        print("Ticket not found.")
        return

    print("\n========== TICKET DETAILS ==========")
    print("Case ID:", ticket["case_id"])
    print("Intent:", ticket["intent"])
    print("Requested Action:", ticket["requested_action"])
    print("Role:", ticket["role"])
    print("Expected Decision:", ticket["expected_decision"])


def run_triage(case_id):
    ticket = get_ticket(case_id)

    display_ticket(ticket)

    if ticket is None:
        return

    result = recommend_action(ticket)

    print("\n========== TRIAGE RESULT ==========")

    for key, value in result.items():
        print(f"{key}: {value}")


def main():
    print("====================================")
    print("   SWYNEX SUPPORT TRIAGE AGENT")
    print("====================================")

    while True:
        print("\n1. View Ticket")
        print("2. Search Tickets")
        print("3. Get Triage Recommendation")
        print("4. Exit")

        choice = input("\nEnter your choice: ").strip()

        if choice == "1":
            case_id = input("Enter Case ID: ").strip()
            ticket = get_ticket(case_id)
            display_ticket(ticket)

        elif choice == "2":
            intent = input(
                "Enter intent (leave blank to skip): "
            ).strip()

            role = input(
                "Enter role (leave blank to skip): "
            ).strip()

            results = search_tickets(
                intent=intent or None,
                role=role or None
            )

            print("\nSearch Results:")

            if results:
                for ticket in results:
                    print(
                        ticket["case_id"],
                        "|",
                        ticket["intent"],
                        "|",
                        ticket["role"]
                    )
                print("Total results:", len(results))
            else:
                print("No matching tickets found.")

        elif choice == "3":
            case_id = input("Enter Case ID: ").strip()
            run_triage(case_id)

        elif choice == "4":
            print("Thank you for using Swynex Support Triage Agent!")
            break

        else:
            print("Invalid choice. Please enter 1, 2, 3, or 4.")


if __name__ == "__main__":
    main()
