"""Plantilla HTML del correo de credenciales temporales.

Genera un correo profesional con la identidad visual de Gastro-AI:
azul marino (#1a3757) como color principal y naranja (#f56e19) como acento.

El HTML usa tablas e inline styles para máxima compatibilidad con clientes de correo
(Gmail, Outlook, Apple Mail, Yahoo). No depende de CSS externo ni de <style> en <head>,
porque muchos clientes los eliminan.
"""

from html import escape


# -- Colores de la marca (tomados de variables.css del frontend) --
_AZUL_MARINO_800 = "#1a3757"
_AZUL_MARINO_900 = "#11253b"
_NARANJA_500 = "#f56e19"
_GRIS_50 = "#f9fafb"
_GRIS_100 = "#f3f4f6"
_GRIS_500 = "#6b7280"
_GRIS_700 = "#374151"
_GRIS_900 = "#111827"
_BLANCO = "#ffffff"


def renderizar(
    nombre: str,
    introduccion: str,
    temporal: str,
    vencimiento: str,
    instrucciones_entrada: str,
    aviso_app_anterior: str | None = None,
) -> str:
    """Genera el HTML del correo de credenciales.

    Parámetros
    ----------
    nombre:
        Nombre del destinatario (se escapa para HTML).
    introduccion:
        Línea introductoria según el motivo (creación, restablecimiento, cambio de correo).
    temporal:
        La contraseña temporal en texto plano (se escapa para HTML).
    vencimiento:
        Texto con la fecha/hora de vencimiento ya formateado.
    instrucciones_entrada:
        Texto que explica qué pedirá el sistema al iniciar sesión.
    aviso_app_anterior:
        Si aplica, aviso sobre la app autenticadora anterior (restablecimiento sin TOTP).
    """
    nombre_seguro = escape(nombre)
    temporal_segura = escape(temporal)
    introduccion_segura = escape(introduccion)
    vencimiento_seguro = escape(vencimiento)
    instrucciones_seguras = escape(instrucciones_entrada)

    seccion_aviso = ""
    if aviso_app_anterior:
        aviso_seguro = escape(aviso_app_anterior)
        seccion_aviso = f"""
            <tr>
              <td style="padding: 16px 20px; background-color: #fff3eb; border-left: 4px solid {_NARANJA_500}; border-radius: 4px; margin: 16px 0;">
                <p style="margin: 0; font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif; font-size: 14px; line-height: 20px; color: {_GRIS_700};">
                  <strong style="color: #b84a06;">Importante:</strong> {aviso_seguro}
                </p>
              </td>
            </tr>
            <tr><td style="height: 16px;"></td></tr>
        """

    return f"""\
<!DOCTYPE html>
<html lang="es">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Gastro-AI</title>
</head>
<body style="margin: 0; padding: 0; background-color: {_GRIS_100}; font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif;">
  <!-- Contenedor exterior -->
  <table role="presentation" cellpadding="0" cellspacing="0" border="0" width="100%" style="background-color: {_GRIS_100};">
    <tr>
      <td align="center" style="padding: 40px 16px;">
        <!-- Tarjeta principal -->
        <table role="presentation" cellpadding="0" cellspacing="0" border="0" width="560" style="max-width: 560px; width: 100%; background-color: {_BLANCO}; border-radius: 12px; overflow: hidden; box-shadow: 0 1px 3px rgba(0,0,0,0.1), 0 1px 2px rgba(0,0,0,0.06);">

          <!-- Encabezado con marca -->
          <tr>
            <td style="background-color: {_AZUL_MARINO_800}; padding: 32px 40px; text-align: center;">
              <h1 style="margin: 0; font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif; font-size: 28px; font-weight: 700; color: {_BLANCO}; letter-spacing: 0.5px;">
                Gastro<span style="color: {_NARANJA_500};">-AI</span>
              </h1>
              <p style="margin: 8px 0 0 0; font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif; font-size: 13px; color: rgba(255,255,255,0.7); letter-spacing: 0.3px;">
                Sistema de Clasificación Gastroenterológica
              </p>
            </td>
          </tr>

          <!-- Cuerpo -->
          <tr>
            <td style="padding: 36px 40px 32px 40px;">
              <table role="presentation" cellpadding="0" cellspacing="0" border="0" width="100%">
                <!-- Saludo -->
                <tr>
                  <td>
                    <p style="margin: 0 0 20px 0; font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif; font-size: 16px; line-height: 24px; color: {_GRIS_900};">
                      Hola, <strong>{nombre_seguro}</strong>.
                    </p>
                  </td>
                </tr>

                <!-- Introducción -->
                <tr>
                  <td>
                    <p style="margin: 0 0 24px 0; font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif; font-size: 15px; line-height: 24px; color: {_GRIS_700};">
                      {introduccion_segura}
                    </p>
                  </td>
                </tr>

                <!-- Contraseña temporal -->
                <tr>
                  <td>
                    <p style="margin: 0 0 8px 0; font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif; font-size: 13px; font-weight: 600; text-transform: uppercase; letter-spacing: 0.5px; color: {_GRIS_500};">
                      Tu contraseña temporal
                    </p>
                  </td>
                </tr>
                <tr>
                  <td style="padding: 16px 24px; background-color: {_GRIS_50}; border: 1px solid #e5e7eb; border-radius: 8px; text-align: center;">
                    <code style="font-family: 'SF Mono', 'Fira Code', 'Fira Mono', 'Roboto Mono', 'Courier New', monospace; font-size: 20px; font-weight: 600; color: {_AZUL_MARINO_800}; letter-spacing: 1.5px;">
                      {temporal_segura}
                    </code>
                  </td>
                </tr>
                <tr><td style="height: 8px;"></td></tr>
                <tr>
                  <td>
                    <p style="margin: 0 0 24px 0; font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif; font-size: 13px; line-height: 18px; color: {_GRIS_500};">
                      Vence el {vencimiento_seguro}, 72 horas después de este mensaje.
                    </p>
                  </td>
                </tr>

                <!-- Separador -->
                <tr>
                  <td style="border-top: 1px solid #e5e7eb; padding-top: 20px;">
                    <p style="margin: 0 0 20px 0; font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif; font-size: 14px; line-height: 22px; color: {_GRIS_700};">
                      {instrucciones_seguras}
                    </p>
                  </td>
                </tr>

                <!-- Aviso de app autenticadora (solo si aplica) -->
                {seccion_aviso}

              </table>
            </td>
          </tr>

          <!-- Pie de página -->
          <tr>
            <td style="background-color: {_GRIS_50}; padding: 24px 40px; border-top: 1px solid #e5e7eb;">
              <p style="margin: 0 0 8px 0; font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif; font-size: 13px; line-height: 18px; color: {_GRIS_500};">
                Si no esperabas este correo, avísale al administrador de Gastro-AI.
              </p>
              <p style="margin: 0; font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif; font-size: 12px; line-height: 16px; color: #9ca3af;">
                Este es un mensaje automático. Por favor, no respondas a este correo.
              </p>
            </td>
          </tr>

          <!-- Barra inferior de marca -->
          <tr>
            <td style="background-color: {_AZUL_MARINO_900}; height: 6px; border-radius: 0 0 12px 12px;"></td>
          </tr>

        </table>

        <!-- Texto debajo de la tarjeta -->
        <p style="margin: 24px 0 0 0; font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif; font-size: 12px; color: #9ca3af; text-align: center;">
          Gastro-AI &middot; Universidad Santiago de Cali
        </p>
      </td>
    </tr>
  </table>
</body>
</html>"""
