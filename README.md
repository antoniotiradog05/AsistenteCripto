# 🚀 Escáner Cuantitativo de Criptomonedas (Top 10)

Un bot de análisis de mercado 100% automático desarrollado en Python. Este script analiza las 10 principales criptomonedas del mercado utilizando matemáticas, estadística y reglas algorítmicas, traduciendo los complejos indicadores técnicos a un **lenguaje sencillo y fácil de entender** para cualquier persona.

> ⚠️ **AVISO LEGAL Y FINANCIERO:** Este proyecto es de código abierto y tiene fines **estrictamente educativos**. El mercado de criptomonedas es altamente volátil. Los resultados de este algoritmo se basan en probabilidades estadísticas pasadas y no garantizan rendimientos futuros. No inviertas dinero basándote únicamente en las señales de este software.

---

## ✨ Características

- 🔍 **Escáner Múltiple:** Analiza automáticamente las 10 criptomonedas más importantes (Bitcoin, Ethereum, Solana, Binance Coin, etc.) de una sola pasada.
- 🗣️ **Lenguaje Humano:** Adiós a la jerga técnica. El bot traduce el RSI, MACD, Medias Móviles y Bandas de Bollinger a conceptos simples como "Precio Inflado", "En Rebajas" o "Fuerza de Compradores".
- ⚙️ **100% Local y Gratuito:** No utiliza APIs de IA de pago ni requiere cuentas en exchanges. Extrae datos públicos en milisegundos usando `ccxt`.
- 💻 **Compatible con Windows:** Incluye corrección nativa (UTF-8) para evitar que la terminal de comandos (CMD) de Windows colapse al imprimir símbolos o colores.

---

## 🛠️ Instalación y Requisitos

Para ejecutar este escáner, necesitas tener instalado **Python 3.10 o superior** (se recomienda la versión 3.12 por compatibilidad de la librería matemática).

1. **Clona este repositorio** en tu ordenador:
   ```bash
   git clone [https://github.com/TU_USUARIO/AsistenteCripto.git](https://github.com/TU_USUARIO/AsistenteCripto.git)
   cd AsistenteCripto
   ```

2. **Instala las dependencias** necesarias ejecutando el siguiente comando en tu terminal:
   ```bash
   pip install ccxt pandas pandas-ta colorama
   ```
   *(Si utilizas el archivo `requirements.txt`, puedes ejecutar: `pip install -r requirements.txt`)*

---

## 🚀 Cómo usarlo

Simplemente abre tu terminal en la carpeta del proyecto y ejecuta el archivo principal:

```bash
python bot.py
```

El script se conectará a Binance automáticamente, descargará el historial de cada moneda, hará los cálculos en tiempo real y te mostrará un panel de resultados codificado por colores con un veredicto para cada una (desde **MALA IDEA AHORA MISMO** hasta **EXCELENTE MOMENTO**).

---

## ⚙️ Personalización

Si quieres que el bot analice otras monedas (por ejemplo, tokens más pequeños o monedas meme), solo tienes que abrir el archivo `bot.py` y editar la lista `top_10_criptos` al principio del código:

```python
top_10_criptos = [
    'BTC/USDT',
    'ETH/USDT',
    'PEPE/USDT', # Puedes añadir las monedas que quieras siempre que existan en Binance
    'SHIB/USDT'
]
```

---

## 🤝 Contribuciones
¡Las contribuciones son siempre bienvenidas! Si tienes ideas para añadir nuevos indicadores matemáticos, optimizar el código o mejorar la interfaz visual en la consola, siéntete libre de hacer un *Fork* del proyecto y enviar un *Pull Request*.