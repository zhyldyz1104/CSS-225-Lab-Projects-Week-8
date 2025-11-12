def check_tasks(items, debuffs):
    tasks = {
        "Climb a mountain": {
            "required_items": ["rope", "coat", "first aid kit"],
            "forbidden_debuffs": ["slow"]
        },
        "Cook a meal": {
            "required_items": ["pan", "groceries"],
            "forbidden_debuffs": ["small"]
        },
        "Write a book": {
            "required_items": ["pen", "paper", "idea"],
            "forbidden_debuffs": ["confusion"]
        }
    }


    for task_name, requirements in tasks.items():
        print(f"\nChecking: {task_name}")


        missing_items = [] #Open new massive to set items (to print later)
        for item in requirements["required_items"]: #Search requred item in requirements and item assigns
            if item not in items:
                missing_items.append(item) #Cannot find and assign to the missing item []


        blocking_debuffs = []
        for debuff in requirements["forbidden_debuffs"]:
            if debuff in debuffs:
                blocking_debuffs.append(debuff)


        if not missing_items and not blocking_debuffs:
            print("✅ Task can be performed!")
        else:
            if missing_items: #If its false print all items with comma
                print("❌ Missing items:", ", ".join(missing_items))
            if blocking_debuffs: #If its false print all items with comma
                print("⚠️ Blocking debuffs:", ", ".join(blocking_debuffs))


# Example list for function
character_items = ["pen", "pan", "paper", "idea", "rope", "groceries", "coat", "first aid kit"]
character_debuffs = [] #Add "small","confusion", "slow"

check_tasks(character_items, character_debuffs)
