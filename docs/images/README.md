# Calculator UI Screenshot

## Cómo agregar la captura de pantalla

1. Abre la calculadora en el navegador: <http://localhost:3000>
2. Abre el panel de historial (botón del reloj) y realiza algunas operaciones
3. Toma una captura de pantalla de la calculadora
4. Guarda la imagen como `calculator-ui.png` en este directorio

## Alternativa: Usar herramienta de captura

Puedes usar cualquiera de estas opciones:

**En el navegador:**

```bash
# Tomar screenshot con Chrome headless
google-chrome --headless --screenshot=/workspaces/web-calculator/docs/images/calculator-ui.png --window-size=1200,900 http://localhost:3000
```

**O manualmente:**

- Presiona `F12` en el navegador
- Ve a la pestaña "Responsive Design Mode" o presiona `Ctrl+Shift+M`
- Ajusta el tamaño a 1200x900
- Haz click derecho > "Capture Screenshot"
- Guarda como `calculator-ui.png` en este directorio

## Dimensiones recomendadas

- **Ancho**: 1200-1600px
- **Alto**: 900-1200px
- **Formato**: PNG con transparencia o fondo oscuro
