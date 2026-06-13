from flask import Flask, request, jsonify
import requests

app=Flask(__name__)

@app.route('/',methods=['POST'])
def index():
    data=request.get_json()
    print(data)
    source_currency=data['queryResult']['parameters']['unit-currency']['currency']
    amount=data['queryResult']['parameters']['unit-currency']['amount']
    target_currency=data['queryResult']['parameters']['currency-name']
    print(source_currency)
    print(amount)
    print(target_currency)

    cf=fetch_conversion_factor(source_currency,target_currency)
    final_amount=amount*cf
    final_amount=round(final_amount,2)

    response={
        'fulfillmentText':"{} {} is {} {}".format(amount,source_currency,final_amount,target_currency)
    }

    # print(final_amount)

    return jsonify(response)

def fetch_conversion_factor(source,target):
    url="https://v6.exchangerate-api.com/v6/34dbf7b1a5c0762261d68217/latest/{}".format(source)

    response=requests.get(url)
    response=response.json()
    res=response['conversion_rates']
    res1=res[target]
    print(res1)
    return res1


if __name__=="__main__":
    app.run(debug=True)
