# === Stage 7: Теги ===
# Project: SkiWax
class SkiTag:
    def __init__(self, tag, ski_id=None):
        self.tag = tag
        self.ski_id = ski_id

    def __repr__(self):
        return f"SkiTag({self.tag}, {self.ski_id})"


class Ski:
    def __init__(self, model, length, stiffness, sharpen_date):
        self.model = model
        self.length = length
        self.stiffness = stiffness
        self.sharpen_date = sharpen_date
        self.tags = []

    def add_tag(self, tag):
        if tag not in self.tags:
            self.tags.append(tag)
            return True
        return False

    def remove_tag(self, tag):
        if tag in self.tags:
            self.tags.remove(tag)
            return True
        return False

    def has_tag(self, tag):
        return tag in self.tags

    def tag_ids(self):
        return [t.ski_id for t in self.tags if t.ski_id is not None]


class SkiTagStore:
    def __init__(self):
        self.by_tag = {}
        self.by_ski_id = {}

    def add_tag(self, ski, tag, ski_id):
        ski_id = ski_id if ski_id is not None else len(self.by_ski_id)
        ski.tags.append(SkiTag(tag, ski_id))
        self.by_tag.setdefault(tag, []).append(ski_id)
        self.by_ski_id.setdefault(ski_id, []).append(tag)
        return ski_id

    def remove_tag(self, ski_id, tag):
        ski = self.find_ski(ski_id)
        if ski and ski.remove_tag(tag):
            ski_id = ski.tag_ids()[-1] if ski.tag_ids() else ski_id
            self.by_tag[tag] = [s for s in self.by_tag[tag] if s != ski_id]
            if ski_id in ski.tag_ids():
                self.by_ski_id[ski_id] = [t for t in self.by_ski_id[ski_id] if t != tag]
            return True
        return False

    def find_by_tag(self, tag):
        return self.by_tag.get(tag, [])

    def find_ski(self, ski_id):
        if ski_id in self.by_ski_id:
            return self.by_ski_id[ski_id]
        return None
