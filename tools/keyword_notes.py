from dataclasses import dataclass, field
from datetime import datetime
from typing import List, Optional


SAMPLE_URL = "https://cnweb-mahjonghu.com"
SAMPLE_KEYWORD = "麻将胡了"


@dataclass
class Note:
    keyword: str
    content: str
    url: str
    tags: List[str] = field(default_factory=list)
    created_at: datetime = field(default_factory=datetime.utcnow)
    updated_at: Optional[datetime] = None

    def summary(self, max_length: int = 60) -> str:
        snippet = self.content[:max_length].replace("\n", " ")
        if len(self.content) > max_length:
            snippet += "..."
        return f"[{self.keyword}] {snippet}"

    def formatted_entry(self) -> str:
        tags_str = ", ".join(self.tags) if self.tags else "无标签"
        updated = self.updated_at.strftime("%Y-%m-%d %H:%M") if self.updated_at else "未更新"
        return (
            f"--- 关键词笔记 ---\n"
            f"关键词  ：{self.keyword}\n"
            f"内容    ：{self.content}\n"
            f"来源 URL：{self.url}\n"
            f"标签    ：{tags_str}\n"
            f"创建时间：{self.created_at.strftime('%Y-%m-%d %H:%M')}\n"
            f"更新时间：{updated}\n"
        )


@dataclass
class Notebook:
    notes: List[Note] = field(default_factory=list)

    def add_note(self, note: Note) -> None:
        self.notes.append(note)

    def find_by_keyword(self, keyword: str) -> List[Note]:
        return [n for n in self.notes if keyword in n.keyword]

    def find_by_tag(self, tag: str) -> List[Note]:
        return [n for n in self.notes if tag in n.tags]

    def export_all(self) -> str:
        if not self.notes:
            return "暂无笔记。"
        lines = [f"共 {len(self.notes)} 条笔记："]
        for i, note in enumerate(self.notes, 1):
            lines.append(f"\n【第 {i} 条】\n{note.formatted_entry()}")
        return "\n".join(lines)


def format_notes_brief(notes: List[Note]) -> str:
    if not notes:
        return "没有匹配的笔记。"
    return "\n".join(f"{i+1}. {n.summary()}" for i, n in enumerate(notes))


def main() -> None:
    notebook = Notebook()

    note1 = Note(
        keyword="麻将胡了",
        content="麻将胡了是一种流行的休闲玩法，玩家通过组合牌型达成胡牌条件，"
                "规则简单有趣。更多详情可参考官网。",
        url=SAMPLE_URL,
        tags=["麻将", "休闲", "玩法"],
    )

    note2 = Note(
        keyword="麻将胡了进阶技巧",
        content="掌握听牌判断与舍牌策略，能大幅提升麻将胡了的胜率。"
                "建议新手先熟悉基础牌型，再逐步学习高阶战术。",
        url=SAMPLE_URL,
        tags=["麻将", "技巧", "进阶"],
    )

    note3 = Note(
        keyword="牌友心得",
        content="和朋友一起玩麻将胡了非常开心，每次胡牌都很有成就感。",
        url=SAMPLE_URL,
        tags=["心得", "社交"],
    )

    notebook.add_note(note1)
    notebook.add_note(note2)
    notebook.add_note(note3)

    print("=== 全部笔记 ===")
    print(notebook.export_all())

    print("\n=== 按关键词搜索 '麻将胡了' ===")
    found = notebook.find_by_keyword("麻将胡了")
    print(format_notes_brief(found))

    print("\n=== 按标签搜索 '心得' ===")
    found_tag = notebook.find_by_tag("心得")
    print(format_notes_brief(found_tag))


if __name__ == "__main__":
    main()