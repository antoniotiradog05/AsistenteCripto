import sys
# Esta línea obliga a Windows a entender los emojis/símbolos correctamente
sys.stdout.reconfigure(encoding='utf-8')

import ccxt
import pandas as pd
import pandas_ta as ta
from colorama import init, Fore, Back, Style
import time

init(autoreset=True)

# ==========================================
# 1. CONFIGURACIÓN DEL TOP 10 DE CRIPTOMONEDAS
# ==========================================
exchange = ccxt.binance()
temporalidad = '1d'  

# Aquí están las 10 principales criptomonedas del mercado
top_10_criptos = [
    'BTC/USDT',   # Bitcoin
    'ETH/USDT',   # Ethereum
    'BNB/USDT',   # Binance Coin
    'SOL/USDT',   # Solana
    'XRP/USDT',   # Ripple
    'ADA/USDT',   # Cardano
    'DOGE/USDT',  # Dogecoin
    'AVAX/USDT',  # Avalanche
    'DOT/USDT',   # Polkadot
    'LINK/USDT'   # Chainlink
]

def obtener_datos(simbolo):
    # Ya no imprimimos aquí para que la pantalla no se llene de texto
    velas = exchange.fetch_ohlcv(simbolo, timeframe=temporalidad, limit=250)
    df = pd.DataFrame(velas, columns=['timestamp', 'open', 'high', 'low', 'close', 'volume'])
    df['timestamp'] = pd.to_datetime(df['timestamp'], unit='ms')
    return df

def calcular_indicadores(df):
    df.ta.ema(length=20, append=True)
    df.ta.ema(length=50, append=True)
    df.ta.sma(length=200, append=True)
    df.ta.rsi(length=14, append=True)
    df.ta.macd(fast=12, slow=26, signal=9, append=True)
    df.ta.bbands(length=20, std=2, append=True)
    
    hoy = df.iloc[-1]
    ayer = df.iloc[-2]
    return hoy, ayer

def analizar_mercado(hoy, ayer):
    puntuacion = 0
    max_puntuacion = 6
    señales = []
    precio = hoy['close']

    col_macd = [c for c in hoy.index if c.startswith('MACD_')][0]
    col_macds = [c for c in hoy.index if c.startswith('MACDs_')][0]
    col_bb_baja = [c for c in hoy.index if c.startswith('BBL_')][0]
    col_bb_alta = [c for c in hoy.index if c.startswith('BBU_')][0]

    # 1. Larga duración (SMA 200)
    if precio > hoy['SMA_200']:
        puntuacion += 1
        señales.append(f"{Fore.GREEN}[+] SALUD GENERAL: Buena (La tendencia de este año es de subida)")
    else:
        señales.append(f"{Fore.RED}[-] SALUD GENERAL: Mala (La tendencia de este año es de caída)")

    # 2. Corta duración (EMA 20 y 50)
    if hoy['EMA_20'] > hoy['EMA_50']:
        puntuacion += 1
        señales.append(f"{Fore.GREEN}[+] MOMENTO ACTUAL: Subiendo (Esta semana hay interés de compra)")
    else:
        señales.append(f"{Fore.RED}[-] MOMENTO ACTUAL: Bajando (Esta semana la gente está vendiendo)")

    # 3. Termómetro de emociones (RSI)
    rsi = hoy['RSI_14']
    if 40 <= rsi <= 65:
        puntuacion += 1
        señales.append(f"{Fore.GREEN}[+] PRECIO JUSTO: Ni muy caro ni muy barato. Tiene espacio para subir.")
    elif rsi > 70:
        señales.append(f"{Fore.RED}[-] PRECIO INFLADO: Está demasiado caro ahora mismo. Riesgo de que caiga.")
    elif rsi < 30:
        puntuacion += 1 
        señales.append(f"{Fore.YELLOW}[+] EN REBAJAS: La gente tiene pánico y lo ha vendido muy barato. Posible oportunidad.")
    else:
        señales.append(f"{Fore.YELLOW}[~] PRECIO ESTANCADO: No hay emociones fuertes en el mercado ahora mismo.")

    # 4. Quién manda ahora (MACD)
    macd_line = hoy[col_macd]
    signal_line = hoy[col_macds]
    if macd_line > signal_line:
        puntuacion += 1
        señales.append(f"{Fore.GREEN}[+] FUERZA: Los compradores tienen el control absoluto.")
    else:
        señales.append(f"{Fore.RED}[-] FUERZA: Los vendedores (pesimistas) tienen el control.")

    # 5. Límites lógicos (Bandas Bollinger)
    bb_baja = hoy[col_bb_baja]
    bb_alta = hoy[col_bb_alta]
    if precio <= bb_baja * 1.02: 
        puntuacion += 1
        señales.append(f"{Fore.GREEN}[+] SUELO TOCADO: El precio ha tocado fondo. Es un gran momento estadístico para entrar.")
    elif precio >= bb_alta * 0.98:
        señales.append(f"{Fore.RED}[-] TECHO TOCADO: Ha subido demasiado rápido de golpe. Cuidado.")
    else:
        puntuacion += 0.5 
        señales.append(f"{Fore.YELLOW}[~] ZONA MEDIA: El precio está en una zona normal, sin tocar extremos.")

    # 6. Alertas de última hora
    macd_ayer = ayer[col_macd]
    signal_ayer = ayer[col_macds]
    if macd_ayer < signal_ayer and macd_line > signal_line:
        puntuacion += 1
        señales.append(f"{Fore.CYAN}[!] ALERTA POSITIVA: El mercado ha despertado HOY con fuerza al alza.")
    else:
        señales.append(f"{Fore.WHITE}[~] SIN ALERTAS: Ningún cambio brusco en las últimas 24 horas.")

    confianza = (puntuacion / max_puntuacion) * 100
    return señales, confianza, precio

def imprimir_panel(simbolo, señales, confianza, precio):
    print("\n" + "="*60)
    print(f"{Back.WHITE}{Fore.BLACK} MONEDA: {simbolo} | PRECIO: ${precio:,.4f} {Style.RESET_ALL}")
    print("="*60)
    
    for señal in señales:
        print(f" {señal}")
    
    print("-" * 60)
    
    if confianza >= 80:
        color = Fore.GREEN
        veredicto = "EXCELENTE MOMENTO (Todo a favor)"
    elif confianza >= 60:
        color = Fore.CYAN
        veredicto = "BUEN MOMENTO (Mayoría a favor)"
    elif confianza >= 40:
        color = Fore.YELLOW
        veredicto = "MEJOR ESPERAR (Mercado indeciso)"
    else:
        color = Fore.RED
        veredicto = "MALA IDEA AHORA MISMO (Peligro de caída)"

    print(f" PUNTUACIÓN DE COMPRA: {color}{confianza:.1f}%{Style.RESET_ALL} -> {color}{veredicto}{Style.RESET_ALL}")
    print("="*60)

# ==========================================
# EJECUCIÓN DEL PROGRAMA (EL ESCÁNER)
# ==========================================
if __name__ == "__main__":
    print(f"\n{Fore.CYAN}🚀 INICIANDO ESCÁNER DE LAS 10 PRINCIPALES CRIPTOMONEDAS...{Style.RESET_ALL}")
    print("Por favor, espera unos segundos mientras analizo el mercado...\n")
    
    for moneda in top_10_criptos:
        try:
            # Descargamos, calculamos y analizamos cada moneda una por una
            df_mercado = obtener_datos(moneda)
            hoy, ayer = calcular_indicadores(df_mercado)
            señales, confianza, precio = analizar_mercado(hoy, ayer)
            
            # Mostramos el resultado de esta moneda
            imprimir_panel(moneda, señales, confianza, precio)
            
            # Hacemos una pausa de 1 segundo para no saturar la conexión a Binance
            time.sleep(1) 
            
        except Exception as e:
            print(f"{Fore.RED}[Error al analizar {moneda}]: No se pudo completar. Saltando a la siguiente...{Style.RESET_ALL}")
    
    print(f"\n{Fore.CYAN}✅ ESCÁNER COMPLETADO. ¡BUENA SUERTE EN EL MERCADO!{Style.RESET_ALL}\n")