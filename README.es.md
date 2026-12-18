# ARA 1486 · Atlas de Agencias Espaciales

[English](README.md) · [Português](README.pt-BR.md) · **Español**

![ARA 1486 demo](assets/demo.gif)

<img src="assets/logo.svg" alt="ARA 1486 logo" width="96" align="left">

**Las agencias espaciales del mundo en una sola pared — edad, capacidades y programas de un vistazo.**

Atlas de agencias y programas espaciales: año de fundación, edad en 2026 y nota de capacidad por vuelos tripulados, lanzadores, sondas y estaciones. Todo se ejecuta en tu máquina: sin cuenta, sin telemetría, sin red externa, sin CDN. Tu JSON nunca sale de la computadora.

<br clear="left">

![Pared de banderas de agencias — una baldosa por agencia, mayor nota primero](assets/print.png)

## Qué hace

- Edad en el año de referencia fijo 2026 y nota de capacidad (0–100): vuelo tripulado 35, lanzadores propios 30, sondas de espacio profundo 20, estaciones espaciales 15.
- Niveles de capacidad (espectro completo / consolidada / emergente) y conteo de agencias con vuelo tripulado.
- La agencia más antigua y la de mayor nota de tu conjunto, calculadas localmente desde las banderas que indiques.
- **Pared de banderas de agencias — una baldosa por agencia, mayor nota primero** — dark premium dashboard, complete interface in English (default), Portuguese and Spanish with a visible EN/PT/ES selector and the preference saved in `localStorage`.

![Gráfico generado por el propio agente](assets/grafico.svg)

## Ejemplo real (demostración determinista)

```console
$ ./bin/ara1486 demo
ARA 1486 Space Agencies Atlas — demo (fixed illustrative set, 2026)
8 agencies · oldest: NASA (1958) · top capability: NASA (100/100) · crewed-capable: 3
  NASA         USA      since 1958  age 68y  score 100/100  full-spectrum
  Roscosmos    Russia   since 1992  age 34y  score 100/100  full-spectrum
  CNSA         China    since 1993  age 33y  score 100/100  full-spectrum
  ESA          Europe   since 1975  age 51y  score  65/100  established
  JAXA         Japan    since 2003  age 23y  score  65/100  established
  ISRO         India    since 1969  age 57y  score  50/100  established
  CSA          Canada   since 1989  age 37y  score  35/100  emerging
  AEB          Brazil   since 1994  age 32y  score   0/100  emerging
```

Un arreglo de agencias o `{"agencies":[...]}`; cada una necesita `name`, `country`, `founded` (año); banderas booleanas `crewed`, `launchers`, `probes`, `stations` opcionales.

```console
$ ./bin/ara1486 atlas exemplo/agencies.json
$ ./bin/ara1486 atlas exemplo/agencies.json --json
```

## Cómo ejecutarlo

```console
$ make check
$ ./bin/ara1486 serve   # http://127.0.0.1:14860
```

Cero dependencias (solo biblioteca estándar de Python). El servidor escucha únicamente en `127.0.0.1:14860`.

## API (solo local)

`GET /api/health` → `{"ok":true,"agente":"ara1486","porta":14860}` · `GET /api/demo` → JSON del análisis de demostración · `POST /api/atlas` con tu JSON → JSON del análisis · `GET /` → página trilingüe (inglés por defecto, selector EN/PT/ES, preferencia guardada).

## Pruebas

`make check` ejecuta la suite completa (núcleo, servidor y comprobaciones trilingües: diccionarios EN/PT/ES con claves idénticas, selector de idioma con preferencia guardada y los tres README enlazados), regenera `assets/grafico.svg` y lo compara byte a byte, y ejecuta la demostración y el archivo de ejemplo.

## Privacidad

Todo se ejecuta en tu máquina: sin cuenta, sin telemetría, sin red externa, sin CDN. Tu JSON nunca sale de la computadora.

## Límites honestos

La demostración incluida es un conjunto pequeño, fijo e ilustrativo (año de referencia 2026), no un registro completo ni oficial; las fechas y banderas están simplificadas para aprender y comparar. Verifica los detalles operativos o históricos con las agencias y fuentes primarias.

## Licencia

MIT © 2026 allyxzs. Ver [LICENSE](LICENSE).
