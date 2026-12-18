# ARA 1486 · Atlas de Agências Espaciais

[English](README.md) · **Português** · [Español](README.es.md)

![ARA 1486 demo](assets/demo.gif)

<img src="assets/logo.svg" alt="ARA 1486 logo" width="96" align="left">

**As agências espaciais do mundo numa parede só — idade, capacidades e programas de relance.**

Atlas de agências e programas espaciais: ano de fundação, idade em 2026 e nota de capacidade por voos tripulados, lançadores, sondas e estações. Tudo roda na sua máquina: sem conta, sem telemetria, sem rede externa, sem CDN. Seu JSON nunca sai do computador.

<br clear="left">

![Parede de bandeiras das agências — um azulejo por agência, maior nota primeiro](assets/print.png)

## O que faz

- Idade no ano de referência fixo 2026 e nota de capacidade (0–100): voo tripulado 35, lançadores próprios 30, sondas de espaço profundo 20, estações espaciais 15.
- Faixas de capacidade (espectro completo / consolidada / emergente) e contagem de agências com voo tripulado.
- A agência mais antiga e a de maior nota do seu conjunto, calculadas localmente das bandeiras que você informar.
- **Parede de bandeiras das agências — um azulejo por agência, maior nota primeiro** — dark premium dashboard, complete interface in English (default), Portuguese and Spanish with a visible EN/PT/ES selector and the preference saved in `localStorage`.

![Gráfico gerado pelo próprio agente](assets/grafico.svg)

## Exemplo real (demonstração determinística)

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

Um array de agências ou `{"agencies":[...]}`; cada uma precisa de `name`, `country`, `founded` (ano); bandeiras booleanas `crewed`, `launchers`, `probes`, `stations` opcionais.

```console
$ ./bin/ara1486 atlas exemplo/agencies.json
$ ./bin/ara1486 atlas exemplo/agencies.json --json
```

## Como rodar

```console
$ make check
$ ./bin/ara1486 serve   # http://127.0.0.1:14860
```

Zero dependências (só biblioteca padrão de Python). O servidor escuta apenas em `127.0.0.1:14860`.

## API (só local)

`GET /api/health` → `{"ok":true,"agente":"ara1486","porta":14860}` · `GET /api/demo` → JSON da análise de demonstração · `POST /api/atlas` com seu JSON → JSON da análise · `GET /` → página trilíngue (inglês padrão, seletor EN/PT/ES, preferência salva).

## Testes

`make check` roda a suíte completa (núcleo, servidor e checagens trilíngues: dicionários EN/PT/ES com chaves idênticas, seletor de idioma com preferência salva e os três READMEs linkados), regenera `assets/grafico.svg` e compara byte a byte, e roda a demonstração e o arquivo de exemplo.

## Privacidade

Tudo roda na sua máquina: sem conta, sem telemetria, sem rede externa, sem CDN. Seu JSON nunca sai do computador.

## Limites honestos

A demonstração incluída é um conjunto pequeno, fixo e ilustrativo (ano de referência 2026), não um registro completo ou oficial; datas e bandeiras são simplificadas para aprendizado e comparação. Confira detalhes operacionais ou históricos com as agências e fontes primárias.

## Licença

MIT © 2026 allyxzs. Veja [LICENSE](LICENSE).
