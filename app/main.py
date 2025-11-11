from fastapi import FastAPI, Query
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import HTMLResponse, FileResponse
from typing import Optional
import os
import sys
sys.path.append('..')
from config import CORS_ORIGINS, STATIC_DIR, STATIC_URL_PATH
from app.dashboards import (
    # KPIs originales
    get_kpi_estado_documentos, get_kpi_vida_util, get_kpi_preferencia,
    # Nuevos KPIs del sistema inteligente
    get_kpi_ingresos_diarios, get_kpi_reconocimiento_facial, 
    get_kpi_tiempo_permanencia, get_kpi_alertas_automaticas,
    get_dashboard_completo
)
from strawberry.fastapi import GraphQLRouter
from app.schema import schema

app = FastAPI(
    title="Sistema Inteligente de Biblioteca - Dashboard BI",
    description="Microservicio integrado para análisis de biblioteca tradicional y sistema de control de acceso inteligente",
    version="2.0.0"
)

# Configuración de archivos estáticos
app.mount(STATIC_URL_PATH, StaticFiles(directory=STATIC_DIR), name="static")

# Configuración CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/", response_class=HTMLResponse)
def root():
    """Página principal del dashboard visual"""
    return FileResponse('static/index.html')

@app.get("/config")
def get_config():
    """Configuración del cliente"""
    from config import PORT
    try:
        from config import PUBLIC_HOST
        host = PUBLIC_HOST
    except ImportError:
        from config import HOST
        host = HOST
    
    return {
        "baseUrl": f"http://{host}:{PORT}",
        "host": host,
        "port": PORT
    }

@app.get("/api")
def api_info():
    """Información de la API"""
    return {
        "message": "Sistema Inteligente de Biblioteca - BI Dashboard",
        "version": "2.0.0",
        "features": [
            "Análisis tradicional de biblioteca",
            "Control de acceso inteligente",
            "Reconocimiento facial",
            "Detección de anomalías",
            "Alertas automáticas",
            "Agente inteligente"
        ],
        "endpoints": {
            "biblioteca_tradicional": [
                "/kpi/estado-documentos",
                "/kpi/vida-util", 
                "/kpi/preferencia"
            ],
            "sistema_inteligente": [
                "/kpi/ingresos-diarios",
                "/kpi/reconocimiento-facial",
                "/kpi/tiempo-permanencia",
                "/kpi/alertas-automaticas"
            ],
            "dashboard_integrado": "/dashboard/completo",
            "dashboard_visual": "/"
        }
    }

# ==================== ENDPOINTS BIBLIOTECA TRADICIONAL ====================
@app.get("/kpi/estado-documentos")
def estado_documentos():
    """Estado actual de los documentos en la biblioteca"""
    return get_kpi_estado_documentos()

@app.get("/kpi/vida-util")
def vida_util():
    """Análisis de vida útil de los documentos"""
    return get_kpi_vida_util()

@app.get("/kpi/preferencia")
def preferencia():
    """Preferencias de préstamo por categoría y tipo de usuario"""
    return get_kpi_preferencia()

# ==================== ENDPOINTS SISTEMA INTELIGENTE ====================
@app.get("/kpi/ingresos-diarios")
def ingresos_diarios(
    desde: Optional[str] = Query(None, description="Fecha inicio (YYYY-MM-DD)"),
    hasta: Optional[str] = Query(None, description="Fecha fin (YYYY-MM-DD)")
):
    """Total de ingresos por día al sistema de biblioteca"""
    return get_kpi_ingresos_diarios(desde, hasta)

@app.get("/kpi/reconocimiento-facial")
def reconocimiento_facial():
    """Estadísticas de reconocimiento facial y precisión del sistema"""
    return get_kpi_reconocimiento_facial()

@app.get("/kpi/tiempo-permanencia")
def tiempo_permanencia():
    """Análisis del tiempo de permanencia de usuarios en la biblioteca"""
    return get_kpi_tiempo_permanencia()

@app.get("/kpi/alertas-automaticas")
def alertas_automaticas():
    """Alertas generadas automáticamente por el agente IA y sistemas ML"""
    return get_kpi_alertas_automaticas()

# ==================== DASHBOARD INTEGRADO ====================
@app.get("/dashboard/completo")
def dashboard_completo():
    """Dashboard integrado con todos los KPIs del sistema tradicional e inteligente"""
    return get_dashboard_completo()

# ==================== ENDPOINTS DE ESTADO DEL SISTEMA ====================
@app.get("/health")
def health_check():
    """Verificación de estado del sistema"""
    try:
        # Intentar cargar datos para verificar conectividad
        from app.data_loader import load_data, load_access_data
        load_data()
        load_access_data()
        return {
            "status": "healthy",
            "timestamp": "2024-11-11T10:30:00Z",
            "services": {
                "database": "connected",
                "ml_models": "operational",
                "facial_recognition": "active",
                "intelligent_agent": "running"
            }
        }
    except Exception as e:
        return {
            "status": "degraded",
            "timestamp": "2024-11-11T10:30:00Z",
            "error": str(e),
            "services": {
                "database": "error",
                "ml_models": "unknown",
                "facial_recognition": "unknown", 
                "intelligent_agent": "unknown"
            }
        }

@app.get("/stats")
def system_stats():
    """Estadísticas rápidas del sistema"""
    try:
        dashboard = get_dashboard_completo()
        if "error" in dashboard:
            return {"error": "No se pudieron cargar las estadísticas"}
        
        resumen = dashboard.get("resumen_ejecutivo", {})
        return {
            "biblioteca": {
                "total_documentos": resumen.get("total_documentos", 0),
                "vida_util_promedio": f"{resumen.get('promedio_vida_util_dias', 0)} días"
            },
            "acceso_inteligente": {
                "ingresos_hoy": resumen.get("ingresos_hoy", 0),
                "eficiencia_facial": f"{resumen.get('eficiencia_reconocimiento', 0)}%",
                "tiempo_promedio_visita": f"{resumen.get('tiempo_promedio_visita_horas', 0)} horas",
                "alertas_pendientes": resumen.get("alertas_pendientes", 0)
            }
        }
    except Exception as e:
        return {"error": f"Error al obtener estadísticas: {str(e)}"}

# ==================== ENDPOINTS AGENTE INTELIGENTE ====================
from app.agente_inteligente import agente_inteligente

@app.get("/ia/anomalias")
def detectar_anomalias():
    """Detección de anomalías usando ML no supervisado"""
    return agente_inteligente.detectar_anomalias_acceso()

@app.post("/ia/consulta")
def procesar_consulta(mensaje: dict):
    """Procesamiento de lenguaje natural para consultas de usuarios"""
    if "mensaje" not in mensaje:
        return {"error": "Campo 'mensaje' requerido"}
    return agente_inteligente.procesar_consulta_nlp(mensaje["mensaje"])

@app.get("/ia/prediccion-afluencia")
def prediccion_afluencia(dias: int = Query(7, description="Días a predecir (1-30)")):
    """Predicción de afluencia usando análisis temporal"""
    if dias < 1 or dias > 30:
        return {"error": "Los días deben estar entre 1 y 30"}
    return agente_inteligente.predecir_afluencia(dias)

@app.get("/ia/patrones-usuarios")
def patrones_usuarios():
    """Análisis de patrones de comportamiento de usuarios"""
    return agente_inteligente.analizar_patrones_usuarios()

@app.get("/ia/estado")
def estado_agente():
    """Estado del agente inteligente y sus modelos"""
    return {
        "agente_activo": True,
        "timestamp": "2024-11-11T10:30:00Z",
        "modelos": agente_inteligente.modelos_activos,
        "version": "1.0.0",
        "capacidades": [
            "Detección de anomalías (ML no supervisado)",
            "Procesamiento de lenguaje natural",
            "Predicción de afluencia",
            "Análisis de patrones de usuarios",
            "Generación automática de alertas",
            "Respuestas automatizadas"
        ]
    }

# Configuración de GraphQL
graphql_app = GraphQLRouter(schema)
app.include_router(graphql_app, prefix="/graphql")
