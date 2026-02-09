def get_valid_marks():
    """
    Collects student marks from user input with proper validation
    Returns a list of valid integer marks
    """
    marks = []
    
    print("Enter student marks (one per line)")
    print("Press Enter twice (empty line) to finish input\n")
    
    while True:
        user_input = input("Mark: ").strip()
        
        # Two empty lines = stop input
        if user_input == "":
            if marks:  # if we already have some marks
                break
            else:
                print("Please enter at least one mark.")
                continue
                
        try:
            mark = int(user_input)
            if 0 <= mark <= 100:
                marks.append(mark)
            else:
                print("Error: Marks must be between 0 and 100. Try again.")
        except ValueError:
            print("Error: Please enter a valid number (integer).")
    
    return marks


def analyze_marks(marks):
    """Calculate statistics and pass/fail counts"""
    if not marks:
        return None
        
    total = sum(marks)
    count = len(marks)
    average = total / count
    highest = max(marks)
    lowest = min(marks)
    
    pass_count = sum(1 for mark in marks if mark >= 50)
    fail_count = count - pass_count
    
    return {
        'count': count,
        'average': average,
        'highest': highest,
        'lowest': lowest,
        'pass_count': pass_count,
        'fail_count': fail_count,
        'pass_percentage': (pass_count / count * 100) if count > 0 else 0
    }


def display_results(results):
    """Display formatted results"""
    if results is None:
        print("\nNo valid marks were entered.")
        return
        
    print("\n" + "="*40)
    print("      STUDENT MARKS ANALYSIS")
    print("="*40)
    print(f"Total students     : {results['count']}")
    print(f"Average mark       : {results['average']:.2f}")
    print(f"Highest mark       : {results['highest']}")
    print(f"Lowest mark        : {results['lowest']}")
    print("-"*40)
    print(f"Passed (≥50)       : {results['pass_count']} ({results['pass_percentage']:.1f}%)")
    print(f"Failed             : {results['fail_count']}")
    print("="*40)


def main():
    print("Student Marks Analyzer")
    print("-"*30)
    
    # Get marks with validation
    marks_list = get_valid_marks()
    
    # Analyze
    results = analyze_marks(marks_list)
    
    # Show results
    display_results(results)
    
    # Optional: show the actual marks list
    if marks_list:
        print("\nMarks entered:", marks_list)


if __name__ == "__main__":
    main()