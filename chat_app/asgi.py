"""
ASGI config for chat_app project.

It exposes the ASGI callable as a module-level variable named ``application``.

For more information on this file, see
https://docs.djangoproject.com/en/5.1/howto/deployment/asgi/
"""

#from chat.routing import websocket_urlpatterns
import os

#from channels.routing import ProtocolTypeRouter, URLRouter
#from channels.security.websocket import AllowedHostsOriginValidator
#from django_channels_jwt_auth_middleware.auth import JWTAuthMiddlewareStack
#from django.core.asgi import get_asgi_application

#from django.core.asgi import get_asgi_application
#from channels.auth import AuthMiddlewareStack


#os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'chat_app.settings')


# Initialize the ASGI application

#application = ProtocolTypeRouter({
#    "http": get_asgi_application(),
#    "websocket": AuthMiddlewareStack(
#        URLRouter(
#            routing.websocket_urlpatterns
#        )
#    ),
#})



#django_asgi_app = get_asgi_application()

#application = ProtocolTypeRouter({
#	'http': django_asgi_app,
#	'websocket': AllowedHostsOriginValidator(
#		JWTAuthMiddlewareStack(
#			URLRouter(websocket_urlpatterns)
#		)
#	)
#})



# asgi.py
import os
from django.core.asgi import get_asgi_application
from channels.routing import ProtocolTypeRouter, URLRouter
from channels.auth import AuthMiddlewareStack
from chat.routing import websocket_urlpatterns

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'your_project.settings')

os.environ["PYTHONIOENCODING"] = "utf-8"

application = ProtocolTypeRouter({
    'https': get_asgi_application(),
    'websocket': AuthMiddlewareStack(
        URLRouter(
            websocket_urlpatterns
        )
    ),
})








