# Guía de Deployment

## Opción 1: Render (Recomendado)

### Pasos:

1. **Crear repositorio en GitHub**
   - Ve a https://github.com/new
   - Crea un nuevo repositorio (puede ser público o privado)
   - NO inicialices con README

2. **Subir tu código a GitHub**
   ```bash
   git init
   git add .
   git commit -m "Initial commit"
   git branch -M main
   git remote add origin https://github.com/TU_USUARIO/TU_REPO.git
   git push -u origin main
   ```

3. **Deployar en Render**
   - Ve a https://render.com y crea una cuenta
   - Click en "New +" → "Web Service"
   - Conecta tu repositorio de GitHub
   - Configuración:
     - **Name**: instagram-downloader (o el que prefieras)
     - **Environment**: Python 3
     - **Build Command**: `pip install -r requirements.txt`
     - **Start Command**: `gunicorn app:app`
     - **Plan**: Free
   - Click en "Create Web Service"
   - Espera 5-10 minutos mientras se despliega

4. **Listo!**
   - Render te dará una URL como: `https://instagram-downloader-xxxx.onrender.com`
   - Tu app estará disponible públicamente en esa URL

### Notas importantes:
- El plan gratuito de Render pone la app en "sleep" después de 15 minutos de inactividad
- La primera carga después del "sleep" puede tardar 30-60 segundos
- Límite de 750 horas/mes en el plan gratuito

---

## Opción 2: Railway

### Pasos:

1. **Crear repositorio en GitHub** (igual que arriba)

2. **Deployar en Railway**
   - Ve a https://railway.app y crea una cuenta
   - Click en "New Project" → "Deploy from GitHub repo"
   - Selecciona tu repositorio
   - Railway detectará automáticamente que es una app Flask
   - Click en "Deploy"

3. **Configurar dominio público**
   - En tu proyecto, ve a "Settings" → "Networking"
   - Click en "Generate Domain"

4. **Listo!**
   - Railway te dará una URL pública

---

## Opción 3: Heroku

### Pasos:

1. **Crear cuenta en Heroku**
   - Ve a https://heroku.com y crea una cuenta

2. **Instalar Heroku CLI**
   ```bash
   # Windows
   winget install Heroku.HerokuCLI
   ```

3. **Login y crear app**
   ```bash
   heroku login
   heroku create nombre-de-tu-app
   ```

4. **Subir código**
   ```bash
   git init
   git add .
   git commit -m "Initial commit"
   git push heroku main
   ```

5. **Abrir la app**
   ```bash
   heroku open
   ```

---

## Opción 4: PythonAnywhere

### Pasos:

1. **Crear cuenta**
   - Ve a https://www.pythonanywhere.com
   - Crea una cuenta gratuita

2. **Subir archivos**
   - Usa el "Files" tab para subir tus archivos
   - O clona desde GitHub

3. **Configurar Web App**
   - Ve a "Web" tab
   - Click en "Add a new web app"
   - Selecciona Flask
   - Configura el path a tu app.py

4. **Instalar dependencias**
   - Abre una consola Bash
   ```bash
   pip install -r requirements.txt
   ```

5. **Reload la web app**

---

## Verificación Post-Deployment

Después de deployar, verifica que:
- ✅ La página principal carga correctamente
- ✅ Puedes pegar una URL de Instagram
- ✅ El video se descarga correctamente

## Troubleshooting

### Error: "Application Error"
- Revisa los logs del servicio
- Asegúrate de que todas las dependencias estén en requirements.txt

### La descarga es muy lenta
- Esto es normal en planes gratuitos
- Considera upgrade a plan de pago si necesitas más velocidad

### Timeout errors
- Algunos servicios gratuitos tienen límites de tiempo de ejecución
- Videos muy largos pueden causar timeout

## Recomendación Final

Para uso personal o pequeño: **Render (Free tier)**
Para uso medio: **Railway** o **Render (Paid)**
Para uso intensivo: **VPS** (DigitalOcean, Linode, etc.)
