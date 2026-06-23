from flask import Flask
from controllers import main

def create_app():
    app = Flask(__name__, template_folder='templates', static_folder='static')
    app.register_blueprint(main)
    return app

if __name__ == '__main__':
    app = create_app()
    app.run(debug=True, port=5000)
    main()
