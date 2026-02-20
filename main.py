def errorcode(n):
    match n:
        case 500:
            print("internal server error")
        case 401:
            print("unauthorised")
        case 400:
            print("Bad Request")
        case 403:
            print("Forbidden")
        case 404:
            print("Not Found")
        case 501:
            print("not implemented")
        case 502:
            print("Service Temporarily Overloaded")
        case 503:
            print("Service Unavailable")
errorcode(404)