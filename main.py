#!/usr/bin/env python3
# An excuse of forgetting the password you just changed "for security" last night
import os
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w") as f:
    f.write("I changed it last night for security and also forgetting exactly what I changed it to")
