# Demoblaze E2E – Playwright + behave (Reto 4)

Proyecto independiente con **Playwright 1.66.0**, **behave 1.3.3** (Gherkin) y Page Object Model.

Escenarios (`features/`):
- `playwright_categorias.feature`: filtrar productos por la categoría Laptops.
- `playwright_carrito.feature`: eliminar un producto previamente agregado al carrito.

Evidencias: `reports/junit/*.xml` y `reports/screenshots/playwright/` (screenshot full-page) ante fallos.

## Estructura
```
playwright-e2e/
├── behave.ini · config.py · requirements.txt · Jenkinsfile
├── features/   (environment.py, steps/common_steps.py, 2 .feature)
└── pages/playwright_pages/   (base_page, home_page, product_page, cart_page, app)
```

## Ejecución local (VS Code)
1. `code playwright-e2e`
2. Terminal:
   ```bash
   python -m venv .venv
   .venv\Scripts\Activate.ps1        # Windows; en Linux/macOS: source .venv/bin/activate
   pip install -r requirements.txt
   playwright install chromium
   ```
3. Credenciales (cuenta de prueba creada previamente en Demoblaze). Nunca van en el código:
   - Opción A (recomendada): copia `.env.example` a `.env` y rellena `DEMOBLAZE_USER` y `DEMOBLAZE_PASSWORD`. `.env` está en `.gitignore` y no se sube al repositorio.
   - Opción B: variables de entorno en la misma terminal donde ejecutas `behave`:
     ```powershell
     $env:DEMOBLAZE_USER="usuario_test"; $env:DEMOBLAZE_PASSWORD="password_test"; $env:HEADLESS="false"
     ```
   Si existen ambas, la variable de entorno tiene prioridad sobre `.env`.
4. `behave` (o `behave --tags=categorias` / `behave --tags=carrito`).

## CI con Jenkins
1. Agente Linux con Python 3.10+ (`python3-venv`) e internet. El pipeline corre como el usuario `jenkins` (sin root), así que las librerías del sistema que necesita Chromium se instalan **una sola vez** como root. Con Jenkins en Docker, después de una primera ejecución (que crea el `.venv`):
   ```bash
   docker exec -u root <contenedor_jenkins> /var/jenkins_home/workspace/playwright-e2e/.venv/bin/playwright install-deps chromium
   ```
   Hay que repetirlo si se recrea el contenedor (no al reiniciarlo). El navegador lo descarga el propio pipeline con `playwright install chromium`.
2. Plugins: Pipeline, Git, JUnit, Credentials Binding.
3. Credencial tipo *Username with password*, ID `demoblaze-test-account` (*Manage Jenkins → Credentials*). El Jenkinsfile la inyecta con `withCredentials` como `DEMOBLAZE_USER` / `DEMOBLAZE_PASSWORD` y Jenkins enmascara la contraseña en el log; no se usa `.env`.
4. Repositorio:
   ```bash
   git init && git add . && git commit -m "feat: Playwright E2E Demoblaze"
   git branch -M main && git remote add origin <URL> && git push -u origin main
   ```
5. Job: *New Item → Pipeline → Pipeline script from SCM*, Git, branch `main`, Script Path `Jenkinsfile`.
6. *Build Now*: stages `Setup` y `E2E Playwright`; resultados en *Test Result*, screenshots en *Artifacts*.

## Riesgos y supuestos
- No ejecutado contra demoblaze.com (sin acceso desde el entorno de generación). Validada sintaxis y matching de steps; la primera corrida real puede requerir ajustes de selectores.
- La categoría se valida solo con "al menos un producto"; es una aserción débil.
- Se asume que agregar al carrito requiere sesión; el escenario de carrito hace login primero.
- La cuenta de prueba debe existir; el proyecto no crea usuarios.
