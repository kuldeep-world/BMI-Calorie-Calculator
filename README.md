# FoodCalorie Meter - Web Version

A browser-based version of the original Python/Tkinter BMI and calorie calculator, built with Streamlit.

## Run locally

1. Open this folder in VS Code.
2. Open the VS Code terminal in this folder.
3. Install Streamlit:

   ```bash
   python -m pip install -r requirements.txt
   ```

4. Start the website:

   ```bash
   python -m streamlit run app.py
   ```

5. The app opens in your browser, usually at `http://localhost:8501`.

## Publish online

Push `app.py` and `requirements.txt` to a GitHub repository. Then sign in at https://share.streamlit.io, choose **Create app**, select the repository, branch, and `app.py` as the main file, and deploy.

## Notes

- The BMI and calorie calculations follow the formulas and adult-only validation in the original desktop program.
- Food calorie values are approximate.
- The meal log is held in the current browser session. This starter version does not use a database or save a permanent history.
