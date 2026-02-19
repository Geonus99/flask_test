class Board:
    def __init__(self, id, title, content, member_id, created_at=None, writer_name=None, writer_uid=None):
        self.id = id  # DB의 PK
        self.title = title
        self.content = content
        self.member_id = member_id  # 작성자의 고유 번호(FK)

        # JOIN을 통해 가져올 추가 정보들 (선택 사항)
        self.writer_name = writer_name
        self.writer_uid = writer_uid
        self.created_at = created_at

    @classmethod
    def from_db(cls, row:dict):
        if not row: return None

        return cls(
            id=row.get('id'),
            title=row.get('title'),
            content=row.get('content'),
            member_id=row.get('member_id'),

            writer_name=row.get('writer_name'),
            writer_uid=row.get('writer_uid'),
            created_at=row.get('created_at')
        )