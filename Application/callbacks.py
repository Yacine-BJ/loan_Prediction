from dash import Input, Output, State, ctx, html, dash_table
import joblib
import pandas as pd

## this code to load the model
MODEL_PATH = 'decision_tree_model.joblib'
SCALER_PATH = 'fitted_scaler.joblib'

try:
    model = joblib.load(MODEL_PATH)
    print("model loaded successfully")
except FileNotFoundError:
    print("file not found, check the path")
    model = None
except Exception as e:
    print("Error, could not load the error : {e}")


try:
    scaler = joblib.load(SCALER_PATH)
    print("Fitted StandardScaler loaded successfully")
except Exception as e:
    print(f"Error loading FITTED scaler: {e}")
    scaler = None

FINAL_COLUMN_ORDER = ['AGE', 'INCOME', 'GENDER', 'MARITAL', 'NUMKIDS', 'NUMCARDS', 'HOWPAID', 'MORTGAGE', 'STORECAR']
def preprocess_input_data(gender, marital, age, salary, kids, cards, payment, mortgage, cars):
    input_data_dict = {
        'AGE' : [age],
        'INCOME' : [salary],
        'GENDER' : [gender],
        'MARITAL': [marital],
        'NUMKIDS' : [kids],
        'NUMCARDS' : [cards],
        'HOWPAID' : [payment],
        'MORTGAGE' : [mortgage],
        'STORECAR' : [cars]
    }
    df = pd.DataFrame(input_data_dict)
    numerical_cols = ['AGE', 'INCOME', 'NUMKIDS', 'NUMCARDS', 'STORECAR']
    cols_to_map_manually = ['GENDER', 'MARITAL', 'HOWPAID', 'MORTGAGE']

    # Apply lowercase and string conversion
    if all(col in df.columns for col in cols_to_map_manually):
        df[cols_to_map_manually] = df[cols_to_map_manually].apply(lambda x: x.astype(str).str.lower())
    if 'GENDER' in df.columns:
        df['GENDER'] = df['GENDER'].map({'male': 1, 'female': 0})
    if 'MARITAL' in df.columns:
        df['MARITAL'] = df['MARITAL'].map({'single': 0, 'married': 1, 'divsepwid': 3})
    if 'HOWPAID' in df.columns:
        df['HOWPAID'] = df['HOWPAID'].map({'weekly': 0, 'monthly': 1})
    if 'MORTGAGE' in df.columns:
        df['MORTGAGE'] = df['MORTGAGE'].map({'yes': 1, 'no': 0})
    print(df)

    if scaler is not None:
        cols_to_scale = [col for col in numerical_cols if col in df.columns]
        if cols_to_scale:
                df[cols_to_scale] = scaler.transform(df[cols_to_scale])

    if FINAL_COLUMN_ORDER:
        df = df[FINAL_COLUMN_ORDER]
    print(df)
    return df


## this code for the submit and reset bottons
def register_callbacks(app):
    @app.callback(
        Output('output-div', 'children'),
        Input('submit-button', 'n_clicks'),
        State('gender-dropdown', 'value'),
        State('marital-dropdown', 'value'),
        State('age-input', 'value'),
        State('salary-input', 'value'),
        State('kids-input', 'value'),
        State('cards-input', 'value'),
        State('payment-dropdown', 'value'),
        State('mortgage-dropdown', 'value'),
        State('cars-input', 'value'),
        prevent_initial_call=True
    )
    def on_submit_callback(n_clicks, gender, marital, age, salary, kids, cards, payment, mortgage, cars):
        ui_message = ""
        try:
            processed_df = preprocess_input_data(
                gender, marital, age, salary, kids, cards, payment, mortgage, cars
            )

            if model is not None and processed_df is not None:
                # Check for any NaNs in the processed_df before prediction
                if processed_df.isnull().values.any():
                    ui_message = "Error"
                    print(ui_message)
                else:
                    prediction = model.predict(processed_df)
                    ui_message = f"the client have: {prediction[0]} loans according to the decision tree model"
        except Exception as e_proc:
            ui_message = f"An error occurred during data processing: {e_proc}"
        return ui_message


    @app.callback(
        Output('gender-dropdown', 'value'),
        Output('marital-dropdown', 'value'),
        Output('age-input', 'value'),
        Output('salary-input', 'value'),
        Output('kids-input', 'value'),
        Output('cards-input', 'value'),
        Output('payment-dropdown', 'value'),
        Output('mortgage-dropdown', 'value'),
        Output('cars-input', 'value'),
        Input('reset-button', 'n_clicks'),
        prevent_initial_call=True
    )
    def on_reset(n_clicks):
        return [None] * 9