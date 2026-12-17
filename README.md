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
3. Variables (cuenta de prueba creada previamente en Demoblaze):
   ```powershell
   $env:DEMOBLAZE_USER="usuario_test"; $env:DEMOBLAZE_PASSWORD="password_test"; $env:HEADLESS="false"
   ```
4. `behave` (o `behave --tags=categorias` / `behave --tags=carrito`).

## CI con Jenkins
1. Agente Linux con Python 3.10+ (`python3-venv`), internet, y permisos para `playwright install --with-deps` (root o dependencias ya instaladas).
2. Plugins: Pipeline, Git, JUnit, Credentials Binding.
3. Credencial tipo *Username with password*, ID `demoblaze-test-account`.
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
