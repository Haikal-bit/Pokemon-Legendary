import streamlit as slt

from predictor import STATS, TYPES, TYPES2, load_models, predict, validate

slt.set_page_config(page_title="Pokemon Legendary Predictions")
slt.title("Pokemon Prediction")
slt.write("Insert Pokemon Attribute For Legendary Prediciton")

try :
    models = slt.cache_resource(load_models)()

except Exception as error :
    slt.error(f"Model couldn't be loaded {error}.")
    slt.stop()

with slt.form("pokemon") :
    left, right = slt.columns(2)
    raw = {
        "Type 1" : slt.selectbox("Type 1", TYPES, index=None, placeholder="Choose Type"),
        "Type 2" : slt.selectbox("Type 2 (if any)", TYPES2, index=None, placeholder="Choose 2nd Type if any")
    }

    raw['Mega'] = slt.checkbox("Mega Evolution")

    columns = slt.columns(3)
    for i, stat in enumerate(STATS) :
        raw[stat] = columns[i % 3].text_input(stat, placeholder=("1 - 255"))

    raw["Generation"] = slt.text_input("Generation", placeholder=("1 - 6"))
    algorithm = slt.selectbox("ML Algorithm", list(models))
    submitted = slt.form_submit_button("Predict")

    if submitted :
        data, error= validate(raw)

        for message in error :
            slt.error(message)

        if not error :
            try : 
                legendary, probability = predict(models[algorithm], data)
            except Exception as error :
                slt.error(f"Prediction failed : {error}")

            else : 
                slt.subheader("Legendary" if legendary else "Not Legendary")
                slt.metric("Legendary probability", f"{probability:.1%}")