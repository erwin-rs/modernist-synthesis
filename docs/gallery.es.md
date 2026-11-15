# Modernist Synthesis: ejemplos, prompts y proceso

[Inicio](../README.es.md) · [English gallery](gallery.md) · [Instalación](installation.md)

Cuatro agentes independientes GPT-6 Luna recibieron la misma skill revisada y consignas en lenguaje natural. Cada uno redactó su prompt y llamó a una herramienta de generación de imágenes. El revisor principal eligió los encargos e inspeccionó los resultados; no escribió los prompts de generación ni produjo las imágenes.

Todos los proyectos son ficticios. Las imágenes se generaron el 15 de noviembre de 2026. Las vistas WebP están redimensionadas y comprimidas para la documentación; los enlaces a PNG conservan las salidas originales.

## Taller de bandoneón

![Reparadora zurda con un bandoneón abierto, lámpara de brazo, dos gatos dormidos y lluvia](images/bandoneon-final.webp)

**Consigna:** una ilustración editorial horizontal sobre el trabajo paciente que nadie ve. Una reparadora zurda ajusta el fuelle abierto a las tres de la mañana; hay una lámpara de brazo, dos gatos sobre el estuche y lluvia en la ventana. Sin texto.

**Decisión visual:** el fuelle organiza el ritmo, la luz une el instrumento y el gesto, y la oscuridad sostiene la quietud. La simplificación conserva personas, objetos y acción.

**Revisión:** la primera versión dejaba ambigua la mano dominante. El mismo agente editó la imagen para que la izquierda anatómica usara la herramienta. Se conservaron el original y ambos prompts. La escena sugiere madrugada; no incluye un reloj que indique exactamente las 3:00.

[Primer resultado](images/bandoneon-initial.webp) · [Prompt original](examples/bandoneon/prompt.txt) · [Prompt de edición](examples/bandoneon/prompt-v2.txt) · [PNG inicial](https://github.com/fedeclavero/modernist-synthesis/releases/download/v1.0.0/bandoneon-initial.png) · [PNG corregido](https://github.com/fedeclavero/modernist-synthesis/releases/download/v1.0.0/bandoneon-final.png)

## Lo que queda: portada de disco

![Lo que queda: abertura de luz y planos que se desvanecen sobre un campo azul](images/memory-album-cover.webp)

**Consigna:** tapa cuadrada para un disco ambient sobre recuerdos que se borran. Título «Lo que queda» y artista ficticia «Nora Cero». Debe funcionar como portada, sin explicar el concepto con texto adicional.

**Decisión visual:** una habitación se sugiere con un umbral y un plano de suelo; sus bordes se fragmentan. El espacio luminoso y el vacío sostienen la metáfora. La habitación fue una interpretación del agente.

**Resultado observado:** formato cuadrado y los dos textos correctos. La abstracción responde al tema en lugar de funcionar como nivel obligatorio de calidad.

[Prompt exacto](examples/memory/prompt.txt) · [Nota del agente](examples/memory/nota.txt) · [PNG original](https://github.com/fedeclavero/modernist-synthesis/releases/download/v1.0.0/memory-album-cover.png)

## Vector 09: campaña de producto

![Zapatilla negra con suela lima gruesa, abertura triangular y titular Ligereza que impulsa](images/vector-09-running-shoe.webp)

**Consigna:** campaña vertical de una zapatilla ficticia negra, con suela verde lima gruesa y abertura triangular en el talón. La marca usa negro, blanco y lima. Mensaje: «Ligereza que impulsa».

**Decisión visual:** la abertura del producto funciona como vacío y geometría. La diagonal lima relaciona ese rasgo con la idea de impulso. La textura del producto convive con una organización editorial clara.

**Resultado observado:** se distinguen los rasgos pedidos y se lee el mensaje. Es un producto inventado: no demuestra fidelidad a una zapatilla comercial de referencia.

[Prompt exacto](examples/running-shoe/prompt.txt) · [Nota del agente](examples/running-shoe/nota.txt) · [PNG original](https://github.com/fedeclavero/modernist-synthesis/releases/download/v1.0.0/vector-09-running-shoe.png)

## Materia en calma: catálogo de cerámica

![Catálogo Materia en calma, con una vasija gris verdosa de gran escala y tipografía editorial](images/korean-ceramics-catalogue.webp)

**Consigna:** portada vertical de una muestra ficticia de cerámica coreana contemporánea. Título «Materia en calma» y subtítulo «Cerámica coreana contemporánea». Interesa la presencia física de las piezas y una mirada editorial actual.

**Decisión visual:** la vasija trabaja como masa espacial. El recorte, la superficie y la sombra dan escala y materialidad; el texto y el intervalo vacío organizan la lectura.

**Límite cultural:** el generador inventó la vasija y no se usó una obra documentada antes de producirla. La comprobación posterior encontró referencias pertinentes para el gris verdoso del celadón, pero eso no autentica el objeto ni representa toda la cerámica coreana. No se hizo una segunda imagen.

[Prompt exacto](examples/ceramics/prompt.txt) · [Comprobación cultural y fuentes](examples/ceramics/comprobacion-cultural.txt) · [PNG original](https://github.com/fedeclavero/modernist-synthesis/releases/download/v1.0.0/korean-ceramics-catalogue.png)

## Qué se comprobó

Se revisaron las cuatro imágenes iniciales y una corrección: tema, detalles solicitados, texto, composición, atribuciones culturales y repetición de la antigua plantilla turística. Las consignas públicas conservan el pedido de diseño y omiten únicamente instrucciones de guardado con rutas locales. Los prompts de generación y edición se mantienen en su idioma original.

La corrección de publicación v1.0.1 agrega un límite explícito para el contenido externo consultado; mantiene las decisiones de dirección de arte usadas en estos ejemplos.

En estos casos aparecieron representaciones, paletas y organizaciones espaciales distintas. No reapareció la combinación fija de sol rojo, paisaje, guarda y esquina geométrica. El resultado sirve como prueba de amplitud en estos encargos, no como demostración universal de ausencia de sesgo.

No hubo comparación con la skill antigua, evaluación ciega, muestreo repetido ni prueba entre distintos modelos de agente. El identificador del agente fue `gpt-6-luna`; la herramienta de imágenes produjo los píxeles y su versión de modelo no quedó registrada de forma independiente en los archivos publicados. Se comparte el proceso para poder entenderlo y adaptarlo, sin prometer reproducción exacta.
