CREATE DATABASE tesis_imagenes;
USE tesis_imagenes;

CREATE TABLE imagenes(
id_imagen INT AUTO_INCREMENT PRIMARY KEY,
nombre VARCHAR(100),
ruta_archivo VARCHAR(255),
formato VARCHAR(20),
resolucion VARCHAR(50),
estado_procesamiento VARCHAR(50),
fecha_carga DATE
);