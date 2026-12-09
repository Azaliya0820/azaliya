"""Сортировка и бинарный поиск множества id по полю записи."""

import bisect

KEYS = {"id", "date", "product", "volume", "destination", "transport", "status"}


def sort_ids(reg, ids, key="date", reverse=False):
    if key not in KEYS:
        raise ValueError(f"неизвестный ключ сортировки: {key!r}")
    return sorted(ids, key=lambda sid: (reg.records[sid][key], sid),
                  reverse=reverse)


def sort_by_keys(reg, ids, *keys, reverse=False):
    """Сортировка по нескольким полям; тай-брейк по id — детерминированный порядок."""
    for k in keys:
        if k not in KEYS:
            raise ValueError(f"неизвестный ключ сортировки: {k!r}")
    return sorted(ids,
                  key=lambda sid: tuple(reg.records[sid][k] for k in keys) + (sid,),
                  reverse=reverse)


def binary_search(reg, ids_sorted, key, value):
    """Поиск id по точному значению key в списке ids_sorted (отсортирован по key)."""
    if key not in KEYS:
        raise ValueError(f"неизвестный ключ поиска: {key!r}")
    keys_list = [reg.records[sid][key] for sid in ids_sorted]
    i = bisect.bisect_left(keys_list, value)
    if i < len(keys_list) and keys_list[i] == value:
        return ids_sorted[i]
    return None