<?php
/**
 * Recoge el formulario de presupuesto y lo envía por correo.
 * Configurable abajo. Funciona tal cual en el hosting de Hostinger.
 */

// ------------------------------------------------------------------ ajustes
$DESTINO   = 'estudios@hipotecas100.es';   // a dónde llegan los avisos
$REMITENTE = 'web@hipotecas100.es';            // buzón del dominio, no un Gmail
$WEBHOOK   = '';                                  // opcional: URL del webhook de n8n
$GRACIAS   = '/gracias/';
$ERROR     = '/contacto/?e=1';

// --------------------------------------------------------------- utilidades
function limpiar($v, $max = 2000) {
    $v = is_string($v) ? $v : '';
    $v = str_replace(["\r", "\0"], '', $v);
    $v = trim(strip_tags($v));
    return mb_substr($v, 0, $max);
}
function cabecera_segura($v) {
    return trim(preg_replace('/[\r\n]+/', ' ', $v));
}
function salir($url) { header('Location: ' . $url, true, 303); exit; }

if ($_SERVER['REQUEST_METHOD'] !== 'POST') salir('/');

// trampa antispam: si el campo oculto viene relleno, es un bot
if (!empty($_POST['empresa_web'])) salir($GRACIAS);

$nombre   = limpiar($_POST['nombre']   ?? '', 120);
$telefono = limpiar($_POST['telefono'] ?? '', 40);
$email    = limpiar($_POST['email']    ?? '', 160);
$ramo     = limpiar($_POST['ramo']     ?? '', 120);
$origen   = limpiar($_POST['origen']   ?? '', 120);
$mensaje  = limpiar($_POST['mensaje']  ?? '', 4000);
$consent  = !empty($_POST['consent']);

if ($nombre === '' || $telefono === '' || !filter_var($email, FILTER_VALIDATE_EMAIL) || !$consent) {
    salir($ERROR);
}

$ip    = $_SERVER['REMOTE_ADDR'] ?? '';
$fecha = date('d/m/Y H:i');

$cuerpo = "Nueva solicitud de presupuesto\n"
        . "==============================\n\n"
        . "Ramo:      $ramo\n"
        . "Página:    $origen\n"
        . "Nombre:    $nombre\n"
        . "Teléfono:  $telefono\n"
        . "Email:     $email\n"
        . "Fecha:     $fecha\n"
        . "IP:        $ip\n\n"
        . "Mensaje:\n" . ($mensaje !== '' ? $mensaje : '(sin mensaje)') . "\n\n"
        . "-- Consentimiento de privacidad aceptado en el formulario --\n";

$asunto   = cabecera_segura("Presupuesto $ramo - $nombre");
$cabeceras = implode("\r\n", [
    'From: Hipotecas 100 <' . $REMITENTE . '>',
    'Reply-To: ' . cabecera_segura($nombre) . ' <' . cabecera_segura($email) . '>',
    'Content-Type: text/plain; charset=UTF-8',
    'X-Mailer: certus-web',
]);

@mail($DESTINO, '=?UTF-8?B?' . base64_encode($asunto) . '?=', $cuerpo, $cabeceras);

// copia opcional al webhook de n8n, para meterlo en el CRM
if ($WEBHOOK !== '') {
    $payload = json_encode([
        'ramo' => $ramo, 'origen' => $origen, 'nombre' => $nombre,
        'telefono' => $telefono, 'email' => $email, 'mensaje' => $mensaje,
        'fecha' => date('c'), 'ip' => $ip,
    ], JSON_UNESCAPED_UNICODE);
    $ch = curl_init($WEBHOOK);
    curl_setopt_array($ch, [
        CURLOPT_POST => true,
        CURLOPT_POSTFIELDS => $payload,
        CURLOPT_HTTPHEADER => ['Content-Type: application/json'],
        CURLOPT_RETURNTRANSFER => true,
        CURLOPT_TIMEOUT => 6,
    ]);
    @curl_exec($ch);
    @curl_close($ch);
}

// registro local por si falla el correo
@file_put_contents(__DIR__ . '/.leads.log',
    date('c') . "\t$ramo\t$nombre\t$telefono\t$email\t" . str_replace("\n", ' ', $mensaje) . "\n",
    FILE_APPEND | LOCK_EX);

salir($GRACIAS);
