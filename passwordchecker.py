import re

def check_password_strength(password):
    feedback = []
    score = 0

    if len(password) >= 8:
        score += 1
    else:
        feedback.append("Password should be at least 8 characters long.")

    if re.search(r'[A-Z]', password):
        score += 1
    else:
        feedback.append("Password should include uppercase letters.")

    if re.search(r'[a-z]', password):
        score += 1
    else:
        feedback.append("Password should include lowercase letters.")

    if re.search(r'\d', password):
        score += 1
    else:
        feedback.append("Password should include digits.")

    if re.search(r'[@$!%*?&#]', password):
        score += 1
    else:
        feedback.append("Password should include special characters (e.g. @, $, !, %, *, ?, &).")
    
    # Strength rating
    if score == 5:
        strength = "Strong"
    elif score >= 3:
        strength = "Medium"
    else:
        strength = "Weak"

    print(f"\nPassword Strength: {strength}")
    if feedback:
        print("Feedback:")
        for f in feedback:
            print('-', f)

# Example usage
user_password = input("Enter your password: ")
check_password_strength(user_password)
