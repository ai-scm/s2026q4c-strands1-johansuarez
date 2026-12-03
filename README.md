# Strands Travel Agent - Johan Suarez

Agente inteligente de asistencia de viajes desarrollado con Strands Agents SDK, basado en el laboratorio de AWS Skill Builder *Create Advanced AI Agents with Strands SDK and Amazon Bedrock*.

Debido a restricciones externas relacionadas con los permisos de acceso a AWS, se adaptó el laboratorio para ejecutar toda su infraestructura en local, manteniendo sus principales objetivos y funcionalidades.

## Funcionalidades

- Búsqueda de vuelos mediante datos simulados.
- Consulta de información meteorológica en tiempo real.
- Selección autónoma de herramientas mediante Agentic AI.
- Memoria conversacional persistente mediante identificadores de sesión.
- Recuperación semántica de información mediante RAG.
- Ejecución mediante Docker Compose.

## Adaptación del laboratorio

| Tecnología original | Alternativa utilizada |
|---|---|
| Strands Agents SDK | Strands Agents SDK |
| Amazon Bedrock / Nova Lite | Ollama / Qwen3 |
| AWS Lambda | Python 3.12 y CLI |
| AWS SAM | Docker Compose |
| Amazon DynamoDB | DynamoDB Local |
| National Weather Service API | National Weather Service API |
| Amazon S3 | Documentos locales |
| Titan Text Embeddings V2 | nomic-embed-text |
| Amazon S3 Vectors | ChromaDB |
| Bedrock Knowledge Bases | RAG local con ChromaDB y Ollama |

La infraestructura y los modelos se ejecutan localmente, sin necesidad de credenciales de AWS. La consulta meteorológica requiere conexión a Internet para acceder a la API pública del National Weather Service.

No es necesario instalar Python ni Ollama directamente en el equipo.

## Instalación y ejecución

### 1. Clonar el repositorio

```bash
git clone URL_DEL_REPOSITORIO
cd s2026q4c-strands1-johansuarez
```

### 2. Configurar las variables de entorno

Desde PowerShell:

```powershell
Copy-Item .env.example .env
```

### 3. Construir la imagen de la aplicación

```bash
docker compose build app
```

### 4. Iniciar los servicios

```bash
docker compose up -d ollama dynamodb
```

Verificar el estado de los contenedores:

```bash
docker compose ps
```

### 5. Descargar los modelos de IA

```bash
docker compose exec ollama ollama pull qwen3:4b-instruct
docker compose exec ollama ollama pull nomic-embed-text
```

Verificar los modelos instalados:

```bash
docker compose exec ollama ollama list
```

### 6. Inicializar la tabla de sesiones

```bash
docker compose run --rm app python -m src.sessions
```

### 7. Indexar la base de conocimiento

```bash
docker compose run --rm app python -m src.rag.vector_store
```

Este proceso genera los embeddings de los documentos de operadores turísticos y los almacena en ChromaDB para su posterior recuperación semántica.

## Ejemplos de uso

### Búsqueda de vuelos

```bash
docker compose run --rm app python main.py "¿Qué aerolíneas ofrecen vuelos a Seattle?"
```

### Información meteorológica

```bash
docker compose run --rm app python main.py "¿Qué tiempo hará en Seattle esta semana?"
```

### Memoria conversacional

```bash
docker compose run --rm app python main.py "Quiero viajar a Seattle" --session-id 123
```

```bash
docker compose run --rm app python main.py "¿Qué tiempo hará allí?" --session-id 123
```

El agente recupera el historial asociado al identificador de sesión para mantener el contexto de la conversación.

### Consulta mediante RAG

```bash
docker compose run --rm app python main.py "¿Qué operadores ofrecen avistamiento de ballenas en Seattle?"
```

### Consulta con múltiples herramientas

```bash
docker compose run --rm app python main.py "Quiero viajar a Seattle. Recomiéndame aerolíneas, dime qué tiempo hará y qué excursiones acuáticas puedo realizar." --session-id 456
```

El agente determina qué herramientas necesita utilizar para responder a la solicitud.

## Pruebas unitarias

```bash
docker compose run --rm app python -m unittest discover -s tests -v
```

El proyecto incluye 12 pruebas unitarias distribuidas entre la búsqueda de vuelos, la integración meteorológica, la persistencia de sesiones y la recuperación de información mediante RAG.

## Persistencia de datos

Docker Compose utiliza tres volúmenes para conservar la información entre ejecuciones:

- `dynamodb-data`: historial de conversaciones.
- `ollama-data`: modelos de IA descargados.
- `chroma-data`: documentos indexados y embeddings.

## Detener los servicios

```bash
docker compose down
```

Para volver a iniciar el proyecto:

```bash
docker compose up -d ollama dynamodb
```

No es necesario descargar nuevamente los modelos ni inicializar las bases de datos si se conservan los volúmenes.

