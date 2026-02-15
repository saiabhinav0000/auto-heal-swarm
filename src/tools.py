import docker
client = docker.from_env()

def get_container_logs(container_name = "victim-container", tail=20):
    try:
        container = client.containers.get(container_name)
        return container.logs(tail=tail).decode('utf-8')
    except Exception as e:
        return f"Error reading logs: {stre(e)}"

def restart_container(container_name="victim-container"):
    try:
        container = client.containers.get(container_name)
        container.restart()
        return f"Successfully restarted {container_name}"
    except Exception as e:
        return f"Failed to restart: {str(e)}"

def execute_command(command, container_name="victim-container"):
    try:
        container = client.containers.get(container_name)
        result = container.exec_run(command)
        return result.output.decode('utf-8')
    except Exception as e:
        return f"Command execution failed: {str(e)}"
