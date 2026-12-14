#!/usr/bin/env python

from pathlib import Path

from flask import Flask, request


app = Flask(__name__)


DATA_ROOT = Path('./data/')


@app.route('/set')
def set():
    # NOTE: We only consider a single query param for now.
    try:
        k, v = next(request.args.items())
    except StopIteration:
        return "Missing key and/or value", 400

    if v == '':
        return f"'{k}' has no value", 400

    with open(DATA_ROOT / k, 'w') as fh:
        fh.write(v)

    return f"'{k}' set to '{v}'", 200


@app.route('/get')
def get():
    k = request.args.get('key')
    if k is None:
        return "No 'key' parameter specified", 400

    try:
        with open(DATA_ROOT / k, 'r') as fh:
            v = fh.read()
    except FileNotFoundError:
        return f"No key '{k}' found", 404

    return v, 200


if __name__ == '__main__':
    app.run(host="0.0.0.0", port=4000, debug=True)
