
# Create dictionary 

def survey_summary(preferences):
    counts = {}
    total = len(preferences)
# loops
    for preference in preferences:
        if preference in counts:
            counts[preference] += 1
        else:
            counts[preference] = 1

    for product, count in counts.items():
        percentage = (count / total) * 100
        print(f"{product}: {percentage:.2f}%")
# Example usage
survey_data = ["coffee", "tea", "coffee", "soda", "tea", "coffee"]
survey_summary(survey_data)
