#!/usr/bin/env python

from flask import Flask


app = Flask(__name__)


@app.route('/set')
def set():
    pass


@app.route('/get')
def get():
    pass


if __name__ == '__main__':
    app.run(host="0.0.0.0", port=4000, debug=True)
