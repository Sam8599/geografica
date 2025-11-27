contexto de la aplicacion

1.	Alcance
El proyecto consiste en el desarrollo de aplicaciones móviles integrados que sirva como apoyo a los usuarios de los microbuses en la ciudad de Santa Cruz de la Sierra.
El proyecto permitirá a los usuarios de los microbuses conocer las rutas o recorridos de los microbuses, así como también, el usuario podrá saber que microbuses pasan por un punto dado de la ciudad y cuál es la ruta de cada línea de microbús. También el usuario puede encontrar las rutas para ir de una parada a otra en la ciudad y determinar cual es la mas optima en termino de tiempo o distancia
El siguiente proyecto incluye el desarrollo de aplicaciones para Smartphones con sistema operativo iOS y/o Android, las mismas que van a guardar y leer la información geográfica en una Base de Datos Centralizada, tal como se muestra en la siguiente ilustración.

2.1.	Aplicación Móvil Usuario
Esta aplicación tendrá las siguientes funcionalidades para los usuarios:
•	Recorrido de línea de microbús, esta opción permitirá al usuario buscar y seleccionar una línea de microbús desde una tabla (ver Pantalla 2) y luego pulsar click sobre la línea e indicar si quiere ver el recorrido de ida, de vuelta o ambas. Una vez seleccionada la línea y el recorrido, se debe mostrar en el plano de la ciudad el recorrido de la línea de microbús seleccionada, se debe indicar con una marca de color verde la partida y con una marca de color rojo la llegada, así como también indicar con flecha el sentido del recorrido de la línea (ver Pantalla 3)

•	Que líneas de microbús pasan aquí, permitirá visualizar en plano de la ciudad que líneas de microbuses pasan dentro de un radio dado por donde se encuentra ubicado el usuario o por un punto donde indique el usuario (ver Pantalla 5). Una vez seleccionada la línea y el recorrido (ver Pantalla 6), se debe mostrar en el plano de la ciudad el recorrido de la línea de microbús seleccionada (ver Pantalla 7).

•	Ruta optima, esta opción permitirá al usuario seleccionar dos puntos (A y B), la aplicación debe dar una lista de posibles rutas para viajar del punto A al B, la lista debe estar ordenada de menor a mayor tomando como impedancia el tiempo, la ruta optima es aquella que toma el menor tiempo de ir del punto A al B.  (Deben investigar y aplicar el algoritmo Dijkstra.). 
La funcionalidad de esta opción está detallada en las figuras abajo mostrada. En la figura 10.1 muestra la pantalla de inicio donde el usuario debe seleccionar dos puntos A y B en el plano (el punto A puede ser el punto donde se encuentra el usuario). La figura 10.2 muestra el icono donde debe pulsar el usuario para que le muestre la lista de rutas posible para ir de A hacia B.  La figura 10.3 muestra al usuario el detalle de la ruta, finalmente en la figura 10.5 se muestra en el mapa la ruta seleccionada.




modulo 1

gestionar usuario .

debemos hacer un CRUD de gestion de usuarios que permita lo siguiente, 

el usuario puede registrarse y obtener beneficios como ser guardar historial de busquedas de las rutas que haya buscado antes

-cuando el usuario esta registrado debe poder hacer login, editar sus datos, y eliminar su cuenta 
pero este modo de eliminar no sera definitivo por detras sino que solo de desactivara su cuenta, debe poder contactarse con soporte
-cerrar session
- registrarse, editar sus datos

habran 2 tipos de usuario el super usuario dueno de la aplicacion y el usuario que usa la aplicacion 


esta aplicacion debe poder permitir usarlo pero no tendra historial de rutas, sino que cuando cierra la aplicacion se borra el cache o la parte donde se guarda su busqueda,pero cuando tiene cuenta o esta registrado se guarda su historial 

ahora el super usuario puede eliminar cuentas de los usuarios pero no puede editarlo
solo puede verlo o eliminarlo , debe poder ver toda sus informacion del usuario, el historial todo eso 

modulo 2

- gestion de micro o bus

aqui el superadmin o admin debe poder hacer 
 
CRUD completo de los micros, crear , editar , eliminar,listar cuando edita podra ver la opcion para colocar imagen del micro

modulo 3

- gestion de lineas 

aqui podremos gestionar las lineas de los micros
debe poder hacer el crud crear linea asignar un nombre , editar la linea , eliminar la linea de micro 

contexto cuando hablo de linea me refiero a el numero con el que identifica la gente de santa cruz al micro como por ejemplo

la 104 roja sale del quior y termina su ruta en la ramada 
la 36 sale de la ciudad de la alegria y termina en la mutualista, entonces a eso me refiero con linea 


debemos hacer esos tres modulos , te voy a pasar un diseno conceptual de ejemplo como guia que hize para que veas mas o menos como lo vamos hacer, lo que tu vas hacer es mejorarlo o dejarlo como esta 
---------------------------------------------------------
te voy a poner en contexto un modulo de autenticacion de usuario que use en otro proyecto lo que vas hacer es usar el mismo pero adaptarlo a lo que necesitamos, lo acomodas bien , me refiero a eliminar lo  que no nos sirve y aumentar lo que necesitemos


este proyecto sera movil con fluter, pero solo para el usuario 
para el admin o super admin debe ser en web para hacer todo esos cambios que te digo pero ahora solo trabajaremos con el backend eso quiere decir que tendremos que tener listo los endpoints para usar otro grupo hara el front

de momento lo que tienes que hacer es crear el proyecto de Django y postgre eso usaremos 
datos de la base de datos esta en el core que te pondre de contexto , del core supongo que no necesitas nada , solo usaras los datos de la base de datos cierto , entonces usa el que te proporciona django cuando lo creas y colocas los datos correctos , como nombre de base de datos usaremos "SIG"

componente reutilizables
"D:\All 02-2025\SIG\Proyecto\Project_SIG\backend\ejemplo\authentication"
"backend\ejemplo\core"