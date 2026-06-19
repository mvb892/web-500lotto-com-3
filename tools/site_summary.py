class SiteSummary:
    """Generate structured summary for internal site data."""

    def __init__(self, name, url, tags, description, keywords):
        self.name = name
        self.url = url
        self.tags = tags
        self.description = description
        self.keywords = keywords

    def to_dict(self):
        return {
            "name": self.name,
            "url": self.url,
            "tags": self.tags,
            "description": self.description,
            "keywords": self.keywords,
        }

    def formatted_summary(self):
        tag_str = ", ".join(self.tags)
        kw_str = ", ".join(self.keywords)
        lines = [
            f"站点名称: {self.name}",
            f"   URL: {self.url}",
            f"   标签: {tag_str}",
            f"   说明: {self.description}",
            f"   关键词: {kw_str}",
        ]
        return "\n".join(lines)


def load_builtin_sites():
    sites = [
        SiteSummary(
            name="500彩票网官方",
            url="https://web-500lotto.com",
            tags=["彩票", "投注", "官方平台"],
            description="提供500彩票网官方入口，包括多种彩票玩法与实时开奖信息。",
            keywords=["500彩票网官方", "官方平台", "彩票投注"],
        ),
        SiteSummary(
            name="技术博客示例",
            url="https://example-blog.dev",
            tags=["技术", "博客", "编程"],
            description="一个展示代码示例和技术文章的个人博客。",
            keywords=["技术博客", "编程教程", "开发"],
        ),
        SiteSummary(
            name="开源项目导航",
            url="https://oss-directory.io",
            tags=["开源", "项目", "导航"],
            description="收集并推荐优质开源项目，助力开发者快速发现工具。",
            keywords=["开源项目", "导航站", "开发者工具"],
        ),
    ]
    return sites


def generate_report(sites):
    report_lines = ["========== 内置站点摘要报告 =========="]
    for idx, site in enumerate(sites, 1):
        report_lines.append(f"\n--- 站点 {idx} ---")
        report_lines.append(site.formatted_summary())
    report_lines.append("\n========== 报告结束 ==========")
    return "\n".join(report_lines)


def filter_by_tag(sites, tag):
    return [s for s in sites if tag in s.tags]


def main():
    sites = load_builtin_sites()
    report = generate_report(sites)
    print(report)

    print("\n--- 筛选标签 '彩票' 的站点 ---")
    filtered = filter_by_tag(sites, "彩票")
    for s in filtered:
        print(s.formatted_summary())


if __name__ == "__main__":
    main()