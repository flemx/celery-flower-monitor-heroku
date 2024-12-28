broker_use_ssl = {
    "ssl_cert_reqs": 0,
    "ssl_ca_certs": None,
    "ssl_certfile": None,
    "ssl_keyfile": None,
    "ssl_validate_certs": False,
}

broker_transport_options = {
    "visibility_timeout": 3600,
    "ssl_cert_reqs": 0,
    "ssl_validate_certs": False,
}

# Disable heartbeat to prevent connection issues
broker_heartbeat = 0
