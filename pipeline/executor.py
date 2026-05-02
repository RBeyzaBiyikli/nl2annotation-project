def sandbox_execute(code, objects, ego):
    local_env = {}
    exec(code, {}, local_env)

    try:
        result = local_env["annotate"](objects, ego)
        return True, result
    except Exception as e:
        return False, str(e)
