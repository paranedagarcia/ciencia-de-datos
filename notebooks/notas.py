from decimal import Decimal, ROUND_HALF_UP
import numpy as np

EXIGENCIA = 0.60
PUNTAJE_MAX = 100.0

def calcular_nota_chile(
    puntaje: float, puntaje_max: float = PUNTAJE_MAX, exigencia: float = EXIGENCIA
) -> float:
  """Calcula la nota en escala chilena (1.0 a 7.0) con redondeo estándar (ROUND_HALF_UP)."""
  if not (0 <= puntaje <= puntaje_max):
    raise ValueError(f"El puntaje debe estar entre 0 y {puntaje_max}")

  puntaje_corte = puntaje_max * exigencia

  if puntaje < puntaje_corte:
    nota = 1.0 + 3.0 * (puntaje / puntaje_corte)
  else:
    nota = 4.0 + 3.0 * (
        (puntaje - puntaje_corte) / (puntaje_max - puntaje_corte)
    )

  # Redondeo aritmético estándar a 1 decimal (ej. 1.25 -> 1.3)
  return float(
      Decimal(str(nota)).quantize(Decimal("0.1"), rounding=ROUND_HALF_UP)
  )
