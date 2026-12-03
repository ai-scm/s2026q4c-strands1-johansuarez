import argparse

from src.agent import create_agent


def main():
    parser = argparse.ArgumentParser(
        description="Strands Travel Agent"
    )

    parser.add_argument(
        "prompt",
        help="Pregunta para el agente de viajes"
    )

    args = parser.parse_args()

    print("Iniciando agente de viajes...\n")

    agent = create_agent()

    response = agent(args.prompt)

    print("\nRespuesta del agente:\n")
    print(response)


if __name__ == "__main__":
    main()