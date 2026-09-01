# $>python format_ft_time.py | cat -e
# Seconds since January 1, 1970: 1,666,355,857.3622 or 1.67e+09 in scientific notation$
# Oct 21 2022$

# Import the datetime module for date/time manipulation (optional, currently unused)
import datetime

# Import the time module to get the current time
import time

# Get the current time as a float value representing seconds since January 1, 1970 (Unix epoch)
second_float = time.time()

# Create a formatted string that displays:
# - The description of what the number represents
# - The raw float value (e.g., 1,666,355,857.3622)
# - The same value in scientific notation with 2 decimal places (e.g., 1.67e+09)
# The :.2e format specifier means "format as scientific notation with 2 decimal places"
output_string = f"Seconds since January 1, 1970, {second_float} or {second_float:.2e} in scientififc notation"

# Print the formatted string to the console
print(output_string)