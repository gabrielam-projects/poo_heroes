import java.util.Arrays;

public class TestRetoSecuenciaJoker {

    static void verificar(boolean condicion, String mensaje) {
        if (!condicion) {
            throw new AssertionError(mensaje);
        }
    }

    public static void main(String[] args) {

        RetoSecuencia directo = new RetoSecuencia(NivelDificultad.FACIL);
        directo.setDificultad(NivelDificultad.MEDIO);
        verificar(directo.getSecuenciaIncompleta().equals(Arrays.asList(3, 6, null, 12, 15)),
                "El setter actualiza la secuencia");
        verificar(directo.evaluarRespuesta("9") && !directo.evaluarRespuesta("6"),
                "El setter actualiza la respuesta");
        directo.setDificultad(NivelDificultad.DIFICIL);
        verificar(directo.evaluarRespuesta("20") && !directo.evaluarRespuesta("9"),
                "El setter actualiza DIFICIL");
        boolean invalido = false;
        try { directo.setDificultad(null); }
        catch (IllegalArgumentException ex) { invalido = true; }
        verificar(invalido && directo.getDificultad() == NivelDificultad.DIFICIL,
                "Un nivel inválido no cambia el problema");
        Joker joker = new Joker();

        // PRUEBA 1: FACIL a MEDIO
        RetoSecuencia reto1 =
            new RetoSecuencia(NivelDificultad.FACIL);

        Mision mision1 =
            joker.plantearMision("1", reto1);
        
        verificar(mision1 != null, "Joker debe crear la misión");

        verificar(
            reto1.getDificultad() == NivelDificultad.MEDIO,
            "La dificultad debe cambiar a MEDIO"
        );

        verificar(
            reto1.getSecuenciaIncompleta().equals(
                Arrays.asList(3, 6, null, 12, 15)
            ),
            "La secuencia MEDIO es incorrecta"
        );

        verificar(
            reto1.evaluarRespuesta("9"),
            "Debe aceptar 9 en MEDIO"
        );

        verificar(
            !reto1.evaluarRespuesta("6"),
            "Debe rechazar 6 en MEDIO"
        );

        // PRUEBA 2: MEDIO a DIFICIL
        RetoSecuencia reto2 =
            new RetoSecuencia(NivelDificultad.MEDIO);

        Mision mision2 =
            joker.plantearMision("2", reto2);
        
        verificar(mision2 != null, "Joker debe crear la misión");

        verificar(
            reto2.getDificultad() == NivelDificultad.DIFICIL,
            "La dificultad debe cambiar a DIFICIL"
        );

        verificar(
            reto2.getSecuenciaIncompleta().equals(
                Arrays.asList(2, 6, 12, null, 30)
            ),
            "La secuencia DIFICIL es incorrecta"
        );

        verificar(
            reto2.evaluarRespuesta("20"),
            "Debe aceptar 20 en DIFICIL"
        );

        verificar(
            !reto2.evaluarRespuesta("9"),
            "Debe rechazar 9 en DIFICIL"
        );

        System.out.println(
            "OK: Joker actualiza correctamente las secuencias MEDIO y DIFICIL"
        );
    }
}
