from agent import Agent
from context_loader import ContextLoader


def main():

    loader = ContextLoader()

    context = loader.load()

    agent = Agent()

    print('=' * 60)
    print('AI Agent (LM Studio)')
    print("Введите 'exit' для завершения работы.")
    print('=' * 60)

    while True:

        question = input('\nВы: ')

        if question.lower() == 'exit':
            break

        print('\nАгент: ', end='')

        agent.ask(question, context)


if __name__ == '__main__':
    main()