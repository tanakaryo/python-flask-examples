from flask import Flask, make_response, request

app = Flask(__name__)

@app.route("/")
def index():
    return "hello world"

@app.route("/health")
def health():
    return "keep alive"

@app.route("/no_content")
def no_content():
    return ({"message":"No content found"},204)

@app.route("/exp")
def index_explicit():
    resp = make_response({"message":"success"})
    resp.status_code = 200
    return resp

data = [
    {
        "id": "b83c29c1-92c0-4c9c-9c4f-4cd2a52f3f10",
        "first_name": "Lukas",
        "last_name": "Meyer",
        "graduation_year": 2003,
        "address": "Hauptstraße 27",
        "city": "Berlin",
        "zip": "10117",
        "country": "Germany",
        "avatar": "http://dummyimage.com/150x100.png/0044aa/ffffff"
    },
    {
        "id": "f1d2983d-470e-4fd9-9e00-0b7b4b2b530a",
        "first_name": "Anna",
        "last_name": "Schubert",
        "graduation_year": 1994,
        "address": "Marktplatz 11",
        "city": "Hamburg",
        "zip": "20095",
        "country": "Germany",
        "avatar": "http://dummyimage.com/160x100.png/aa0000/ffffff"
    },
    {
        "id": "c9eb0afe-e645-407b-a664-ddee3e7f87c5",
        "first_name": "Fabian",
        "last_name": "Gruber",
        "graduation_year": 1987,
        "address": "Mozartgasse 8",
        "city": "Wien",
        "zip": "1010",
        "country": "Austria",
        "avatar": "http://dummyimage.com/180x100.png/ffaa00/000000"
    },
    {
        "id": "2c1b92dd-2ea3-43cf-b734-91afeb2ce56e",
        "first_name": "Sophie",
        "last_name": "Huber",
        "graduation_year": 2001,
        "address": "Lindengasse 42",
        "city": "Graz",
        "zip": "8010",
        "country": "Austria",
        "avatar": "http://dummyimage.com/140x100.png/33cc33/ffffff"
    },
    {
        "id": "77f3fa41-3898-4642-8fce-42b4a49a1c8b",
        "first_name": "Jonas",
        "last_name": "Fechter",
        "graduation_year": 1980,
        "address": "Bergstraße 5",
        "city": "München",
        "zip": "80331",
        "country": "Germany",
        "avatar": "http://dummyimage.com/190x100.png/990099/ffffff"
    }
]

@app.route("/data_count")
def get_data():
    try:
        if data and len(data) > 0:
            return {"message":f"User count in data is {len(data)}"}
        else:
            return {"message":"Data is empty"}, 500
    except NameError:
        return {"message":"Data is not found"}, 404
    
@app.route("/name_search")
def name_search():
    query = request.args.get("q")
    
    if query is None:
        return {"message":"Query parameter 'q' is missing"}, 400
    
    if query.strip() == "" or query.isdigit():
        return {"message":"Invalid input parameter"}, 422
    
    for person in data:
        if query.lower() in person["first_name"].lower():
            return person, 200
        
    return {"message":"Person has not been found"}, 404

@app.route("/count")
def count():
    try:
        return {"message":f"Total person count in data is {len(data)}"}, 200
    
    except NameError:
        return {"message":"Data is not found"}, 500
    
@app.get("/person/<uuid:UUID>")
def find_by_uuid(UUID):
    
    for person in data:
        if person["id"] == str(UUID):
            return person, 200
    
    return {"message":"Person has not been found"}, 404

@app.delete("/person/<uuid:UUID>")
def delete_by_uuid(UUID):
    
    for person in data:
        if person["id"] == str(UUID):
            data.remove(person)
            return {"message":f"Person with ID of {UUID} is deleted."}, 200
        
    return {"message":"Person has not been found"}, 404

@app.post("/person")
def add_person():
    new_user = request.get_json()
    
    if not new_user:
        return {"message":"No data has been provided or invalid parameters"}, 422
    
    try:
        data.append(new_user)
        return {"message":f"User has been added to the data.{new_user}"}, 201
    except NameError as e:
        return {"message":"User could not be saved to data"}, 500

@app.errorhandler(404)
def api_not_found(error):
    return {"message":"API is not found"}, 404


@app.errorhandler(Exception)
def handle_exceptions(error):
    return {"message":str(error)}, 500

@app.route("/testing500")
def testing500():
    raise Exception("Test for exception error")


def main():
    print("Hello from python-flask-examples!")


if __name__ == "__main__":
    main()
    app.run(debug=True)
