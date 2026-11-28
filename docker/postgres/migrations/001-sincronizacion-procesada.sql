-- Completa bases locales ya existentes sin borrar datos de usuarios o reservas.
-- En una base nueva, 01-schema.sql ya creó esta tabla y este cambio no hace nada.
CREATE TABLE IF NOT EXISTS sincronizacion_procesada (
    solicitud_id VARCHAR(64) PRIMARY KEY,
    fecha TIMESTAMP(6) WITH TIME ZONE NOT NULL
);
