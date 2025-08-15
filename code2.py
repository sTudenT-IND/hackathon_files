import base64

# Base64 encoded string from the logs
base64_string_1 = 'ZG9lc250X3RyYXNoX2xvZ3Mh'
decoded_string_1 = base64.b64decode(base64_string_1).decode('utf-8')

# Print the decoded string
print("Decoded String 1:", decoded_string_1)