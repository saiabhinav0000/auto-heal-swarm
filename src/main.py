import time
import sys
from colorama import Fore, Style, init
from agents import analyst_agent, engineer_agent, gatekeeper_agent
from tools import get_container_logs, restart_container, execute_command

init(autoreset=True)

def main():
    print(f"{Fore.CYAN} Agent Swarm Started. Monitoring 'victim-container' logs...{Style.RESET_ALL}")
    last_processed_log_length = 0

    while True:
        try:
            logs = get_container_logs()
            if "ERROR" in logs or "CRITICAL" in logs:
                if len(logs) == last_processed_log_length:
                    time.sleep(2)
                    continue
                print(f"\n{Fore.RED}[!] Anomaly detected! Triggering Swarm...{Style.RESET_ALL}")
                print(f"{Fore.YELLOW} Analyst Agent Scanning...{Style.RESET_ALL}")
                analysis = analyst_agent.invoke({"logs": logs})
                root_cause = analysis.content
                print(f" Root Cause: {root_cause}")

                print(f"{Fore.BLUE} Engineer Agent Devising Fix...{Style.RESET_ALL}")
                fix_proposal = engineer_agent.invoke({"cause": root_cause})
                command = fix_proposal.content.strip()
                print(f"Proposed Command: {command}")

                print(f"{Fore.MAGENTA} Gatekeeper Validating...{Style.RESET_ALL}")
                validation = gatekeeper_agent.invoke({"command": command})
                verdict = validation.content.strip()
                
                if "SAFE" in verdict:
                    print(f"{Fore.GREEN} Command Approved. Executing..{Style.RESET_ALL}")
                    if "restart" in command.lower():
                        result = restart_container()
                    else:
                        result = execute_command(command)
                    print(f"Execution Result: {result}")
                    last_processed_log_length = len(get_container_logs())
                else:
                    print(f"{Fore.RED} Command BLOCKED by Gatekeeper: {command}{Style.RESET_ALL}")
            else:
                sys.stdout.write(".")
                sys.stdout.flush()
            time.sleep(3)
        except KeyboardInterrupt:
            print("\n Stopping Swarm.")
            break
        except Exception as e:
            print(f"Error in loop: {e}")
            time.sleep(5)

if __name__ == "__main__":
    main()
