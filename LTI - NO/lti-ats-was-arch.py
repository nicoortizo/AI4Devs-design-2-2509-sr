from diagrams import Diagram, Cluster
from diagrams.aws.general import Users
from diagrams.aws.network import Route53, CloudFront, APIGateway
from diagrams.aws.storage import S3
from diagrams.aws.security import Cognito
from diagrams.aws.compute import Lambda
from diagrams.aws.database import Aurora
from diagrams.aws.management import Cloudwatch
from diagrams.aws.engagement import SES


# Atributos gráficos opcionales para mejorar el diagrama
graph_attr = {
    "fontsize": "40",
    "bgcolor": "white",
    "splines": "ortho",
    "labelloc": "t",
    "fontname": "Helvetica",
}

with Diagram(
    "LTI ATS - Arquitectura AWS (Alto nivel)",
    show=False,
    filename="lti_ats_aws_arch",
    outformat="png",
    direction="LR",
    graph_attr=graph_attr,
):
    # Usuarios externos e internos
    internal_users = Users("Recruiters / HR\nHiring Managers / Admins")
    candidates = Users("Candidatos")

    with Cluster("AWS Cloud (Region)"):
        # Capa de borde y frontend
        with Cluster("Entrega Web\n(DNS + CDN + Frontend)"):
            dns = Route53("Route 53\n(DNS)")
            cdn = CloudFront("CloudFront\n(CDN)")
            web_frontend = S3("S3\nWeb App estática")

        # Autenticación
        with Cluster("Identidad\n& Autenticación"):
            auth_cognito = Cognito("Cognito\nUser Pool")

        # Backend serverless
        with Cluster("Backend API\n(Serverless)"):
            api = APIGateway("API Gateway\nHTTPS API")

            # Agrupamos Lambdas por dominio lógico
            with Cluster("LTI Core Lambdas"):
                lambda_auth = Lambda("Auth & Tenants")
                lambda_jobs = Lambda("Jobs & Pipeline")
                lambda_candidates = Lambda("Candidates & Apps")
                lambda_interviews = Lambda("Interviews & Emails")

                lambdas = [
                    lambda_auth,
                    lambda_jobs,
                    lambda_candidates,
                    lambda_interviews,
                ]

        # Capa de datos
        with Cluster("Data Layer"):
            db = Aurora("Aurora\n(PostgreSQL)")
            attachments_bucket = S3("S3\nCVs & Adjuntos")

        # Observabilidad y correo
        with Cluster("Observabilidad\n& Comunicación"):
            logs = Cloudwatch("CloudWatch\nLogs & Métricas")
            mail = SES("Amazon SES\nEmails")

    # Flujos de usuario → frontend
    internal_users >> dns
    candidates >> dns

    dns >> cdn >> web_frontend

    # La Web App usa Cognito para login y API Gateway para la API
    web_frontend >> auth_cognito
    web_frontend >> api

    # API Gateway enruta a las Lambdas
    api >> lambdas

    # Lambdas acceden a la base de datos y a S3 de adjuntos
    for fn in lambdas:
        fn >> db
        fn >> attachments_bucket
        fn >> mail
        fn >> logs

    # API Gateway también genera logs de acceso
    api >> logs
