
def http_status(status):
    match status:
        case 200:
            return "OK"
        case 400:
            return "Bad Request"
        case 500:
            return "Internal Server Error"
        case _:
            return "Unknown Status"
        
# Example usage
print(http_status(200))  # Output: OK
print(http_status(400))  # Output: Bad Request
print(http_status(500))  # Output: Internal Server Error
print(http_status(600))  # Output: Unknown Status