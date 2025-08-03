1. How to request data: Send an HTTP GET request with the Order ID to the microservice
on localhost: 4000.
Example call: 
import requests
r = requests.get("http://127.0.0.1:4000/track_order/7")

2. How to receive data: parse the JSON response from the microservice.
Example call: 
print(r.json())

3. The image shows the UML diagram, representing the interactions between the
test program, the microservice A and the JSON data file.
![UML_diagram.png](UML_diagram.png)