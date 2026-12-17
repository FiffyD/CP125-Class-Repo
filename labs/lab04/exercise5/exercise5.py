# Lab 04 Exercise 5: Unique Visitors
def count_unique_visitors(saturday_visitors, sunday_visitors):
    return len(set(saturday_visitors + sunday_visitors))
