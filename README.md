# deps-observability-instrumentation

## Overview
This Python package offers a robust solution for enhancing observability in Python applications. It allows you to send log and trace signals using the OpenTelemetry protocol and provides instrumentations for FastAPI, external HTTP clients, and deps-pubsub.

## Features
- **Logging**: Capture and record detailed logs of application events and errors.
- **Tracing**: Implement distributed tracing to visualize and understand the flow of requests through your application components.

## Installation
To install the `deps-observability-instrumentation` package, follow these steps:

1. **Add as a Submodule**:
   ```bash
    git submodule add git@<path_to_the_package> ../vendors/deps-observability-instrumentation
   ```

2. **Include in Poetry**:
   ```toml
    deps-observability-instrumentation = { path = "../vendors/deps-observability-instrumentation", develop = true }
   ```

3. **Update and Install Dependencies**:
   ```bash
    poetry lock --no-update
    poetry install
    ```


## Usage
The package currently supports two providers: Azure and OTLP. Please refer to the .env.example file to include the necessary values in your environment.

To integrate the package into your application, follow these steps:

1. **Import Required Modules**:
   ```python
    from deps_observability_instrumentation import (
    instrument_messaging, 
    setup_instrumentation, 
    instrument_fast_api, 
    instrument_external_clients
    )
    ```

2. **Initialize Log and Trace Exporters**:
    ```python
    setup_instrumentation()
    ```

3. **Instrument FastAPI**:
    ```python
    from fastapi import FastAPI

    app = FastAPI()
    instrument_fast_api(app)
    ```
4. **Instrument deps-pubsub**:
    ```python
    from some_pubsub_library import RabbitMQConsumer, RabbitMQProducer

    consumer = RabbitMQConsumer()
    producer = RabbitMQProducer()
    instrument_messaging(producer=producer, consumer=consumer)
    ```

5. **Instrument External HTTP Clients**:
    ```python
    from some_http_client_library import RestClient, RestClient2

    client_1 = RestClient()
    client_2 = RestClient2()
    instrument_external_clients([client_1, client_2])
    ```

## Contributing

Contributions to the `deps-observability-instrumentation` package are welcome! Please feel free to submit pull requests, report issues, or suggest new features.