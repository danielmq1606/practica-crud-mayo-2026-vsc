# El periódico de Lechería

Aplicación web de periódico digital desarrollada con Django y diseño de estilo tradicional inspirada en el Financial Times.

## 📰 Descripción

Este proyecto es una plataforma de noticias donde los usuarios pueden registrarse, iniciar sesión, publicar artículos, editar y eliminar sus propias publicaciones, y gestionar un perfil personal público.

La aplicación cumple con las siguientes características:

- CRUD completo de artículos.
- Autenticación de usuarios con registro, login y logout.
- Perfil público y edición de perfil.
- Control de permisos: solo el autor puede editar o eliminar sus artículos.
- Diseño frontend clásico con HTML5, CSS y JavaScript vanilla.

## 🧱 Stack tecnológico

- Python 3.14+
- Django 6.x
- SQLite (configuración por defecto)
- HTML5 semántico
- CSS3 estructurado (estilo periódico impreso)
- JavaScript vanilla para interacciones ligeras

## 📁 Estructura del proyecto

```
practica-crud-mayo-2026-vsc/
├── manage.py
├── README.md
├── db.sqlite3
├── elperiodico/
│   ├── __init__.py
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
└── core/
    ├── __init__.py
    ├── admin.py
    ├── apps.py
    ├── forms.py
    ├── models.py
    ├── urls.py
    ├── views.py
    ├── migrations/
    │   └── __init__.py
    ├── templates/
    │   └── core/
    │       ├── base.html
    │       ├── home.html
    │       ├── signup.html
    │       ├── login.html
    │       ├── article_form.html
    │       ├── article_confirm_delete.html
    │       ├── article_detail.html
    │       ├── profile_public.html
    │       └── profile_edit.html
    └── static/
        └── core/
            ├── css/styles.css
            └── js/main.js
```

## 🧩 Modelos de datos

### Usuario (`core.User`)

| Campo | Tipo | Descripción |
|---|---|---|
| `username` | `CharField` | Nombre de usuario único |
| `email` | `EmailField` | Correo electrónico |
| `password` | `CharField` | Contraseña hasheada |
| `avatar_url` | `URLField` | URL de la imagen de perfil |
| `about_me` | `TextField` | Biografía pública |
| `website_url` | `URLField` | Sitio web personal |

### Artículo (`core.Article`)

| Campo | Tipo | Descripción |
|---|---|---|
| `title` | `CharField` | Título del artículo |
| `content` | `TextField` | Cuerpo del artículo |
| `created_at` | `DateTimeField` | Fecha de creación |
| `updated_at` | `DateTimeField` | Fecha de última edición |
| `author` | `ForeignKey(User)` | Autor del artículo |

## 🔐 Autenticación y permisos

- Rutas públicas:
  - `/` → Home con feed de artículos.
  - `/signup/` → Registro de usuarios.
  - `/login/` → Inicio de sesión.
  - `/perfil/<username>/` → Perfil público del autor.
- Rutas protegidas (login requerido):
  - `/articulo/nuevo/` → Crear artículo.
  - `/articulo/<pk>/editar/` → Editar artículo propio.
  - `/articulo/<pk>/eliminar/` → Eliminar artículo propio.
  - `/perfil/editar/` → Editar el perfil del usuario autenticado.
  - `/logout/` → Cerrar sesión (requiere `POST`).

### Regla de permiso crítica

Solo el autor del artículo puede editar o eliminar ese artículo. Si un usuario intenta acceder a la edición de un artículo ajeno, Django devuelve un error `403 Forbidden`.

## ⚙️ Configuración inicial

### 1. Crear entorno virtual

```bash
python -m venv .venv
```

### 2. Activar el entorno

```powershell
.\.venv\Scripts\Activate.ps1
```

### 3. Instalar Django

```bash
pip install django
```

### 4. Migrar la base de datos

```bash
python manage.py makemigrations
python manage.py migrate
```

### 5. Crear superusuario (opcional)

```bash
python manage.py createsuperuser
```

### 6. Ejecutar servidor

```bash
python manage.py runserver
```

Después, abre en el navegador:

```text
http://127.0.0.1:8000/
```

## 🧠 Rutas principales

| Ruta | Nombre | Descripción |
|---|---|---|
| `/` | `home` | Página principal con feed de artículos |
| `/signup/` | `signup` | Registro de usuario |
| `/login/` | `login` | Inicio de sesión |
| `/logout/` | `logout` | Cierre de sesión (POST) |
| `/articulo/nuevo/` | `article_create` | Crear nuevo artículo |
| `/articulo/<pk>/editar/` | `article_update` | Editar artículo propio |
| `/articulo/<pk>/eliminar/` | `article_delete` | Eliminar artículo propio |
| `/articulo/<pk>/` | `article_detail` | Ver artículo completo |
| `/perfil/editar/` | `profile_edit` | Editar perfil del usuario autenticado |
| `/perfil/<username>/` | `profile_public` | Perfil público del autor |

## 🎨 Diseño y experiencia

El frontend se diseñó con estética de prensa tradicional:

- Fondo crema claro y tipografía serif.
- Layout limpio y modular.
- Cabecera clásica con navegación centrada.
- Cartas de artículo con extractos claros y jerarquía tipográfica.

## 🧪 Notas importantes

- `AUTH_USER_MODEL` está configurado como `core.User`.
- `LogoutView` está implementado con formulario `POST` para evitar errores `405`.
- El perfil de usuario muestra una imagen de avatar si la URL es válida; si falla la carga, se muestra un placeholder con la inicial.

## ✅ Mejora posible

Si quieres llevar este proyecto a producción, se recomienda:

- Cambiar `DEBUG = False` en `elperiodico/settings.py`.
- Utilizar PostgreSQL en lugar de SQLite.
- Configurar `ALLOWED_HOSTS` correctamente.
- Proteger la clave secreta con variables de entorno.

---

## 📌 Autor
Desarrollado para `El periódico de Lechería` con Django y una experiencia de estilo periódico clásico.
