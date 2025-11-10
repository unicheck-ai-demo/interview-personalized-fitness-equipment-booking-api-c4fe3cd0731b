 1  # Interview Tasks
 2  
 3  ## Task 1: Nutrition Logging Validation
 4  There is an issue in the system where logging a meal allows excessively high calorie values. Users should not be able to submit a meal entry with more than 10,000 calories. Please identify and fix the validation logic so that any attempt to log a meal with calories above 10,000 is rejected.
 5  
 6  ## Task 2: Equipment Availability Calculation
 7  The equipment availability feature calculates how many hours are left for equipment booking each day. Currently, it only counts full hours booked and ignores minutes. This leads to inaccurate availability reports. Please refactor the calculation so that fractional hours are correctly accounted for when subtracting booked time from the total day hours.