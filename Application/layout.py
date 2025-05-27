from dash import html, dcc


def create_layout():
    return html.Div([
        html.H1("User Input Form", className="title"),

        html.Div([
            html.Label("Select your Gender"),
            dcc.Dropdown(['Male', 'Female'], id='gender-dropdown'),
        ], className="form-group"),

        html.Div([
            html.Label("Select your Marital"),
            dcc.Dropdown(['Married', 'Single', 'Divsepwid'], id='marital-dropdown'),
        ], className="form-group"),

        html.Div([
            html.Label("Enter your Age"),
            dcc.Input(id='age-input', type='number', placeholder="Enter age"),
        ], className="form-group"),

        html.Div([
            html.Label("Enter your yearly salary"),
            dcc.Input(id='salary-input', type='number', placeholder="Enter salary"),
        ], className="form-group"),

        html.Div([
            html.Label("Enter how many kids do you have"),
            dcc.Input(id='kids-input', type='number', placeholder="Number of kids"),
        ], className="form-group"),

        html.Div([
            html.Label("Enter how many cards do you have"),
            dcc.Input(id='cards-input', type='number', placeholder="Number of cards"),
        ], className="form-group"),

        html.Div([
            html.Label("How do you get paid"),
            dcc.Dropdown(['Monthly','Weekly'], id='payment-dropdown'),
        ], className="form-group"),

        html.Div([
            html.Label("Do you have a mortgage"),
            dcc.Dropdown(['Yes', 'No'], id='mortgage-dropdown'),
        ], className="form-group"),

        html.Div([
            html.Label("How many cars do you have"),
            dcc.Input(id='cars-input', type='number', placeholder="Number of cars"),
        ], className="form-group"),

        html.Br(),

        html.Div([
            html.Button("Submit", id="submit-button", className="submit-btn", n_clicks=0),
            html.Button("Reset", id="reset-button", className="reset-btn", n_clicks=0),
        ], className="button-group"),

        html.Div(id="output-div", className="output")
    ], className="form-container")