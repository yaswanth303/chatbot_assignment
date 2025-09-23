# tracer_setup.py
import os
from phoenix.otel import register

# Set environment variables for Phoenix connection
# os.environ["PHOENIX_API_KEY"] = "your_phoenix_api_key"
os.environ["PHOENIX_COLLECTOR_ENDPOINT"] = "http://localhost:6006"

tracer_provider = register(
      project_name="default",
      endpoint="http://localhost:6006/v1/traces",
      set_global_tracer_provider=False,
      auto_instrument=True # This automatically instruments CrewAI and other libraries
    )
tracer = tracer_provider.get_tracer(__name__)
# Register the tracer with Phoenix
# tracer_provider = register(project_name="my-llm-app")
# tracer = tracer_provider.get_tracer(__name__)

print("Tracer is set up and ready to use.")
