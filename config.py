import environ

env = environ.Env()

environ.Env.read_env()

LM_STUDIO_HOST = env('LM_STUDIO_HOST', default='http://localhost:1234/v1')
LM_STUDIO_API_KEY = env('LM_STUDIO_API_KEY', default='lm-studio')
MODEL_NAME = env('MODEL_NAME', default='')

CONTEXT_FILE = env('CONTEXT_FILE', default='knowledge.txt')