import argparse

from src.agent import create_agent
from src.sessions import (
    get_session_history,
    update_session_history
)


def main():
    parser = argparse.ArgumentParser(
        description="Strands Travel Agent"
    )

    parser.add_argument(
        "prompt",
        help="Pregunta para el agente de viajes"
    )

    parser.add_argument(
        "--session-id",
        default=None,
        help="Identificador de la conversación"
    )

    args = parser.parse_args()

    print("Iniciando agente de viajes...\n")

    messages = []

    if args.session_id:
        print(f"[Session] ID: {args.session_id}")

        messages = get_session_history(
            args.session_id
        )

        print(
            f"[Session] Mensajes recuperados: "
            f"{len(messages)}"
        )

    agent = create_agent(messages=messages)

    response = agent(args.prompt)

    if args.session_id:
        update_session_history(
            args.session_id,
            agent.messages
        )

        print("[Session] Historial actualizado")

    print("\nRespuesta del agente:\n")
    print(response)


if __name__ == "__main__":
    main()