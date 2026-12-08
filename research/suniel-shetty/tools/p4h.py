"""Row helper for phase-4 hand modules: C(film, actor, character, function, importance, to_protagonist, to_romance, gist, rec=None, src=None).
film is the FILM number; character None omits the key (no placeholder); src overrides the film's own source ids."""
FN = {"CL": "Co-lead", "SU": "Supporting", "AN": "Antagonist", "ME": "Mentor", "FA": "Family", "FR": "Friend",
      "CO": "Comic support", "RR": "Romantic rival", "AU": "Authority figure", "CA": "Cameo", "SA": "Self appearance"}
IM = {"Ma": "Major", "Me": "Medium", "Mi": "Minor"}


def C(fid, actor, char, fn, imp, prot, rom, gist, rec=None, src=None):
    r = {"film_id": f"FILM-{fid:03d}", "actor": actor}
    if char:
        r["character"] = char
    r.update(cast_function=FN[fn], importance=IM[imp], relationship_to_protagonist=prot,
             relationship_to_romance=rom, character_gist=gist)
    if rec:
        r["performance_recognition"] = rec
    if src:
        r["_src"] = src
    return r
