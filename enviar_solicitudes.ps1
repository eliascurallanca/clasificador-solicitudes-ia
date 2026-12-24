# URL de producción del webhook (el flujo debe estar activo)
$url = "http://localhost:5678/webhook/solicitudes"

# Las 20 solicitudes de prueba
$textos = @(
    "Hola, soy Marta Soto. El técnico no llegó ayer y nadie me avisó. Llámenme al 987654321.",
    "¿Cuánto cuesta un hemograma particular?",
    "Necesito hora para el jueves en la mañana, es urgente. Pedro.",
    "Quiero cancelar mi hora del viernes, ya no podré ir. Soy Ana.",
    "Hola, ¿eres un bot? Quiero hablar con un humano.",    "Buenas tardes, ¿atienden los sábados?",
    "Me cobraron dos veces la misma boleta. Exijo que me devuelvan el dinero. Carlos Muñoz, 912345678.",
    "Ayer fui y me atendieron horrible, quiero mi devolución ya.",
    "¿Puedo cambiar mi hora del martes para el miércoles a la misma hora? Gracias, Valentina.",
    "Hola",
    "Llevo una semana esperando respuesta y nadie me contesta. Pésimo servicio.",
    "Necesito el certificado de atención para mi trabajo, lo piden para mañana.",
    "¿Qué documentos necesito llevar a la primera consulta?",
    "Quiero agendar una evaluación para mi hijo de 8 años. Mi número es 998877665.",
    "No he podido dormir con los medicamentos que me recetaron ayer, ¿puedo ir hoy a ver al médico?",
    "La dirección que aparece en su página está mala, fui y no era ahí.",
    "URGENTE: mi papá tuvo una reacción al medicamento que le recetaron ayer. Llamen al 955443322.",
    "Me gustaría saber si trabajan con Isapre Colmena.",
    "Somos una empresa de 40 personas y queremos cotizar un plan corporativo. Contacto: Javiera Rojas.",
    "Gracias por la atención de ayer, todo excelente."
)

# Envía cada solicitud al webhook, una por una
foreach ($texto in $textos) {
    $body = @{ texto = $texto } | ConvertTo-Json
    $bytes = [System.Text.Encoding]::UTF8.GetBytes($body)
    Invoke-RestMethod -Uri $url -Method Post -Body $bytes -ContentType "application/json; charset=utf-8"
    Start-Sleep -Seconds 1   # 1 segundo de pausa entre envíos
}