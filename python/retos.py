import re
from abc import ABC, abstractmethod
from nivel_dificultad import NivelDificultad


class Reto(ABC):
    def __init__(self, descripcion: str, dificultad: NivelDificultad):
        self.descripcion = descripcion
        self.dificultad = dificultad
        self._mision = None

    @abstractmethod
    def evaluar_respuesta(self, respuesta: str) -> bool:
        pass

    @abstractmethod
    def generar_problema(self) -> None:
        pass

    def _asociar_mision(self, mision) -> None:
        """Contexto de la misión: Mision se registra aquí desde su constructor.

        Un reto pertenece a una sola misión; asociarlo a otra distinta lanza
        RuntimeError para que una misión cerrada no pueda "liberar" su reto.
        """
        if self._mision is not None and self._mision is not mision:
            raise RuntimeError("El reto ya pertenece a otra misión")
        self._mision = mision

    def admite_modificaciones(self) -> bool:
        """True si el reto no tiene misión (en preparación) o su misión sigue activa.

        El estado se consulta en vivo, sin copiarlo.
        """
        return self._mision is None or self._mision.esta_activa()

    def _exigir_modificable(self) -> None:
        """Las operaciones que modifican el reto la llaman antes de tocar datos."""
        if not self.admite_modificaciones():
            raise RuntimeError("La misión del reto no está activa")

    def aumentar_dificultad(self) -> None:
        self._exigir_modificable()
        if self.dificultad == NivelDificultad.FACIL:
            self.dificultad = NivelDificultad.MEDIO

        elif self.dificultad == NivelDificultad.MEDIO:
            self.dificultad = NivelDificultad.DIFICIL

class RetoSecuencia(Reto):

    def __init__(self, dificultad: NivelDificultad):
        super().__init__("Completar la secuencia numérica", dificultad)

        self.patron_numerico = []
        self.secuencia_incompleta = []
        self.respuesta_correcta = 0

        self.generar_problema()

    @property
    def dificultad(self):
        return self._dificultad

    @dificultad.setter
    def dificultad(self, nivel):
        if not isinstance(nivel, NivelDificultad):
            raise ValueError("Nivel de dificultad no válido")
        if getattr(self, "_mision", None) is not None:
            self._exigir_modificable()
        self._dificultad = nivel
        if hasattr(self, "patron_numerico"):
            self.generar_problema()

    def generar_problema(self) -> None:
        self._exigir_modificable()

        if self.dificultad == NivelDificultad.FACIL:

            self.patron_numerico = [2, 4, 6, 8, 10]
            self.respuesta_correcta = 6

        elif self.dificultad == NivelDificultad.MEDIO:

            self.patron_numerico = [3, 6, 9, 12, 15]
            self.respuesta_correcta = 9

        elif self.dificultad == NivelDificultad.DIFICIL:

            self.patron_numerico = [2, 6, 12, 20, 30]
            self.respuesta_correcta = 20

        else:
            raise ValueError("Nivel de dificultad no válido")

        self.secuencia_incompleta = self.patron_numerico.copy()

        if self.dificultad == NivelDificultad.DIFICIL:
            self.secuencia_incompleta[3] = None
        else:
            self.secuencia_incompleta[2] = None

    def evaluar_respuesta(self, respuesta: str) -> bool:

        if not isinstance(respuesta, str):
            return False

        respuesta = respuesta.strip()

        if not respuesta:
            return False

        if not re.fullmatch(r"[+-]?[0-9]+", respuesta):
            return False

        try:
            numero = int(respuesta)

            if numero < -2147483648 or numero > 2147483647:
                return False

            return numero == self.respuesta_correcta

        except ValueError:
            return False

    def obtener_secuencia_incompleta(self) -> list:
        return self.secuencia_incompleta.copy()
