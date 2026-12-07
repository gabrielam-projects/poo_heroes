public class TestIntegracionMVP {
    static void comprobar(boolean ok) { if (!ok) throw new AssertionError("Integracion MVP"); }
    static void rechazado(Runnable accion) {
        try { accion.run(); } catch (IllegalStateException e) { return; }
        throw new AssertionError("Se acepto un cambio en un reto cerrado");
    }
    public static void main(String[] args) {
        RetoSecuencia secuencia = new RetoSecuencia(NivelDificultad.FACIL);
        Mision primera = new Joker().plantearMision("secuencia", secuencia);
        Partida partida = new Partida(); Batman heroe = new Batman();
        partida.agregarMision(primera);
        comprobar(heroe.resolverMision(primera, "9"));
        comprobar(heroe.acreditarRecompensa(primera));
        comprobar(!partida.acreditarRecompensa(heroe, primera));
        comprobar(heroe.consultarSaldo() == 110 && partida.getRecompensasGlobales() == 10);
        rechazado(() -> secuencia.setDificultad(NivelDificultad.DIFICIL));
        rechazado(secuencia::generarProblema);
        comprobar(secuencia.getDificultad() == NivelDificultad.MEDIO && secuencia.evaluarRespuesta("9"));

        RetoRutaCorta ruta = new RetoRutaCorta("A", "D");
        Mision segunda = new GreenGoblin().plantearMision("ruta", ruta);
        partida.agregarMision(segunda);
        comprobar(ruta.costoMinimo() == 6 && heroe.resolverMision(segunda, "A-B-D"));
        comprobar(partida.acreditarRecompensa(heroe, segunda));
        comprobar(!heroe.acreditarRecompensa(segunda));
        comprobar(heroe.consultarSaldo() == 120 && partida.getRecompensasGlobales() == 20);
        comprobar(!new GreenGoblin("A", "B").aplicar(ruta));
        comprobar(ruta.costoMinimo() == 6);

        RetoSecuencia bloqueado = new RetoSecuencia(NivelDificultad.FACIL);
        Mision tercera = new Mision("bloqueada", bloqueado);
        partida.agregarMision(tercera);
        for (int i = 0; i < 3; i++) comprobar(!tercera.procesarIntento("mal"));
        rechazado(() -> bloqueado.setDificultad(NivelDificultad.MEDIO));
        comprobar(!tercera.procesarIntento("6") && !heroe.acreditarRecompensa(tercera));
        comprobar(!tercera.aplicarDificultad(null));
        comprobar(heroe.consultarSaldo() == 120 && partida.getRecompensasGlobales() == 20);
        System.out.println("OK: secuencias, rutas, estados y recompensas integradas");
    }
}
