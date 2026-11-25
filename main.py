tickets = []
ticket_counter = 1

for typeshitbitch in range (3):
    print("Ticket {typeshitbitch + 1}")
    problem = input("what problem was reported? ")

    if "wifi" in problem.lower() or "network" in problem.lower():#a limit might be that this is only trained for keywords. 
        category = "Networking"

    elif "computer" in problem.lower() or "keyboard" in problem.lower():
        category ="hardware"

    else: 
        category = "software"
    ticket_id = f"DP-{ticket_counter:03d}"
    ticket = {
         "ticket_id": ticket_id,
         "problem": problem,
         "category": category,
         "status": "open"
}
    tickets.append(ticket)
    ticket_counter+= 1

    print("ticket recieved: ", problem)
    print("problem category: ", category)


    print("\n=========== DESKPULSE TICKETS===========")
    for ticket in tickets:
        print("\n-------------------------------------------------")
        print("ticket id: ", ticket["ticket_id"])
        print("problem: ", ticket["problem"])
        print("category: ", ticket["category"])
        print("status: ", ticket["status"])
        print("---------------------------------------------------")

print("\n=============== TICKET SUMMARY ===============")
hardware_count = 0
networking_count = 0
software_count= 0 

for ticket in tickets:
    category = ticket["category"].lower()

    if category == "hardware":
        hardware_count +=1
    elif category == "networking":
        networking_count +=1
    elif category == "software":
        software_count+=1 

print("total tickets: ", len(tickets))
print("hardware tickets: ", hardware_count)
print("networking tickets: ", networking_count)
print("software tickets: ", software_count)

print("\n================= SEARCH TICKETS ==============")
search_id = input(" enter ticket ID to search: ").upper()

found = False 
for ticket in tickets:
    if ticket["ticket_id"] == search_id:
        print("\n ticket found BABY! ")
        print("Ticket ID:", ticket["ticket_id"])
        print("problem: ", ticket["problem"])
        print("category: ", ticket["category"]) 
        print("status: ", ticket["status"])
        found = True
if not found:
    print("sorry baby, ticket not found. ")