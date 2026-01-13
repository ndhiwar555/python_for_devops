
env = input("Enter Environment:")

if env == "prd":
    print("\n Don't deploy on friday...")
elif env == "uat":
    print("\nTake backup & deploy")
else:
    print("Deploy on ", env)