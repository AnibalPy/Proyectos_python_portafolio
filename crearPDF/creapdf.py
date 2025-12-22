
import jinja2
import pdfkit

def crea_pdf(ruta_template, info, rutacss=''):
    nombre_template = ruta_template.split('/')[-1]
    ruta_template = ruta_template.replace(nombre_template, '')  

   # print(nombre_template)
   # print(ruta_template)

    env = jinja2.Environment(loader=jinja2.FileSystemLoader(ruta_template))
    template = env.get_template(nombre_template)
    html = template.render(info)    

    # Configurar la ruta de wkhtmltopdf
    config = pdfkit.configuration(wkhtmltopdf='C:\\Program Files\\wkhtmltopdf\\bin\\wkhtmltopdf.exe')
    
    options = {
        'page-size': 'A4',
        'margin-top': '0.75in',
        'margin-right': '0.75in',
        'margin-bottom': '0.75in',
        'margin-left': '0.75in',
        'encoding': "UTF-8",
        'no-outline': None,
        'enable-local-file-access': None
    }

    pdfkit.from_string(html, 'certificado.pdf', options=options, configuration=config)

if __name__ == '__main__':
    ruta_template = './template.html'
    info = {"nombreAlumno": "Juan Perez", "nombreCurso": "Python Avanzado"}
    rutacss = './estilos.css'

    crea_pdf(ruta_template, info, rutacss)
    
