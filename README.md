1) Crear un entorno virtual 
2) Instalar las dependencias que vienen en requeriments.txt
3) Crear el archivo .env el cual pondras las credenciales de tu base de datos este archivo se crea en el directorio raiz de la app
4) Este archivo crea las tablas directamente en tu base de datos asi que no crear tablas ya que esto podria generar problemas futuros
5) Para ver los endpoints debera iniciar el sistema con el comando unicorn app.main:app --reload y agregar al final de la url /docs