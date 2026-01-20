def build_intervals(timestamps, gap=2):
    if not timestamps:
        return []

    timestamps.sort()
    intervals = []

    start = prev = timestamps[0]

    for t in timestamps[1:]:
        if t - prev <= gap:
            prev = t
        else:
            intervals.append({
                "start": round(start, 2),
                "end": round(prev, 2)
            })
            start = prev = t

    intervals.append({
        "start": round(start, 2),
        "end": round(prev, 2)
    })

    return intervals
