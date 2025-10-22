from flask import Flask, request, render_template_string
import pandas as pd

app = Flask(__name__)

HTML = '''
<!doctype html>
<title>Prueba carga CSV Version2</title>
<h1>Sube tu archivo CSV</h1>
<form method=post enctype=multipart/form-data>
  <input type=file name=file>
  <input type=submit value=Procesar>
</form>
{% if data %}
  <h2>Contenido del archivo CSV</h2>
  <pre>{{ data }}</pre>
{% endif %}
'''

@app.route('/', methods=['GET', 'POST'])
def upload_file():
    data = ''
    if request.method == 'POST':
        file = request.files.get('file')
        if not file:
            return "No se subió ningún archivo"
        try:
            df = pd.read_csv(file)
            # Convertir el DataFrame a texto para mostrar (resumen)
            data = df.head().to_string()
        except Exception as e:
            return f"Error leyendo el CSV: {e}"
    return render_template_string(HTML, data=data)

if __name__ == '__main__':
    app.run(debug=False, host='0.0.0.0')
