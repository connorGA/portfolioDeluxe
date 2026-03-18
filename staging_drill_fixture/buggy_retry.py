def read_retry_after(headers: dict[str, str]) -> int:
    value = headers["Retry-After"]
    return int(value)
