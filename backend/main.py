from app.graph.graph import build_graph


def main():
    pr_url = input("Enter PR URL: ").strip()

    graph = build_graph()

    result = graph.invoke({
        "pr_url": pr_url
    })

    report = result["report"]

    print(report.model_dump_json(indent=2))

    with open("review_output.json", "w", encoding="utf-8") as f:
        f.write(report.model_dump_json(indent=2))


if __name__ == "__main__":
    main()