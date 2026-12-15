# ROADMAP — visillos-excelencia

Lo que está por hacer o por decidir. Lo ya hecho pero sin comprobar está en
`TESTING.md`.

## Pendiente

### Arreglos comunes con luisito-u
Las dos plantillas comparten la paginación a doble cara y el salto opcional
entre capítulos. Mantener ambos comportamientos a la par. Visillos conserva
los parámetros de margen y sangría, la interpretación del interlineado y los
documentos propios del centro.

### Validar parámetros (menor)
Estado: **propuesta**. `lista-figuras`, `lista-tablas`, `doble-cara` y
`contar-palabras` aceptan cualquier valor sin avisar. Un `assert` con mensaje claro
ayudaría a los alumnos que se equivoquen al escribirlos.

### Pruebas automáticas (menor)
Las pruebas de paginación cubren una y dos caras. Queda ampliar la cobertura
a figuras, tablas, ecuaciones, referencias y anexos.

## Comprobaciones cerradas

- 0.4.0 (11-12-2026): adaptada a las pautas del centro. Bibliografía antes de los
  anexos, contador con el índice y sin anexos, visto bueno del tutor y compromiso
  de integridad, y el ejemplo reorganizado con los apartados de las pautas.

- La 0.3.0 está disponible en Typst Universe. El
  [PR de publicación](https://github.com/typst/packages/pull/6140)
  se integró el 21 de octubre de 2026.
- El ejemplo compila con Typst 0.13.0, el mínimo declarado. Esa versión
  muestra avisos de la dependencia transitiva Elembic 1.1.1.

## Descartado (no re-proponer)

- **`abstract: true` buscando solo su fichero.** Un paquete no puede abrir ficheros
  de la carpeta del alumno: las rutas tienen que escribirse en el `main.typ`.
- **Logo como tupla `("Logo.svg", 30%)`** y **bibliografía como
  `("apa", "Bibliografía")`**: mismo problema de rutas, quitan flexibilidad y
  cambiarían el `main.typ` de quien ya usa la plantilla.
