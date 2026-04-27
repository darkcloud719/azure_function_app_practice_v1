import azure.functions as func
import logging

def main(req: func.HttpRequest) -> func.HttpResponse:
    logging.info("HTTP trigger processed request.")

    name = req.params.get("name")

    if not name:
        try:
            req_body = req.get_json()
            name = req_body.get("name")
        except ValueError:
            name = None

    if name:
        return func.HttpResponse(f"Hello, {name}, send_to_queue!")
    else:
        return func.HttpResponse("Hello, World!")