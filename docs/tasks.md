# Interview Tasks

## Task 1: Nutrition Logging Validation
There is an issue in the system where logging a meal allows excessively high calorie values. Users should not be able to submit a meal entry with more than 10,000 calories. Please identify and fix the validation logic so that any attempt to log a meal with calories above 10,000 is rejected.

## Task 2: Equipment Availability Calculation
The equipment availability feature calculates how many hours are left for equipment booking each day. Currently, it only counts full hours booked and ignores minutes. This leads to inaccurate availability reports. Please refactor the calculation so that fractional hours are correctly accounted for when subtracting booked time from the total day hours.

## Task 3: Daily Machine Usage CLI Tool
Our operations team needs a simple command-line utility to view how busy each piece of equipment was on any given day. They should be able to run a console command with the equipment ID and the date, and receive a JSON report showing, for each hour from 0 to 23, how many bookings were made in that slot. Please implement this new command so staff can monitor usage patterns without opening the web interface.
