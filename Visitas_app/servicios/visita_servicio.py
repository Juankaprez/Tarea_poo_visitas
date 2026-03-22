class VisitaServicio:
    def __init__(self):
        self._visitantes = []

    def agregar_visitante(self, visitante):
        for v in self._visitantes:
            if v.cedula == visitante.cedula:
                raise ValueError("La cédula ya existe")
        self._visitantes.append(visitante)

    def obtener_visitantes(self):
        return self._visitantes

    def eliminar_visitante(self, cedula):
        cedula = str(cedula)
        for v in self._visitantes:
            if v.cedula == cedula:
                self._visitantes.remove(v)
                break