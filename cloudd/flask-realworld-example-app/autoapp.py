# -*- coding: utf-8 -*-
"""Create an application instance."""
from flask.helpers import get_debug_flag

from conduit.app import create_app
from conduit.settings import DevConfig, ProdConfig
import time
if not hasattr(time, "clock"):
    time.clock = time.perf_counter

from conduit.app import create_app# python
# Fichier: `flask-realworld-example-app/autoapp.py`
import time
if not hasattr(time, "clock"):
    time.clock = time.perf_counter

from flask.helpers import get_debug_flag
from conduit.app import create_app
from conduit.settings import DevConfig, ProdConfig

CONFIG = DevConfig if get_debug_flag() else ProdConfig
app = create_app(CONFIG)
CONFIG = DevConfig if get_debug_flag() else ProdConfig

app = create_app(CONFIG)
