#!/usr/bin/env python

from flask import Flask, request


app = Flask(__name__)


DATA = dict()


@app.route('/set')
def set():
    # NOTE: We only consider the first query param for now.
    k, v = next(request.args.items())
    DATA[k] = v

    return f"'{k}' set to '{v}'", 200


@app.route('/get')
def get():
    k = request.args.get('key')
    if k is None:
        return "No 'key' parameter specified", 400

    v = DATA.get(k)
    if v is None:
        return f"No key '{k}' found", 404

    return v, 200


if __name__ == '__main__':
    app.run(host="0.0.0.0", port=4000, debug=True)
