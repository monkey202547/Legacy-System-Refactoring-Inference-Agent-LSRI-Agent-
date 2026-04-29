from langgraph.graph import StateGraph, END
from state import RefactorState
from agents import probe_parser_agent, ddd_planning_agent, risk_and_transition_agent

def build_workflow():
    # 1. 初始化状态图
    workflow = StateGraph(RefactorState)

    # 2. 注册节点 (将我们的 Agent 注册为执行节点)
    workflow.add_node("parser_node", probe_parser_agent)
    workflow.add_node("ddd_node", ddd_planning_agent)
    workflow.add_node("risk_node", risk_and_transition_agent)

    # 3. 定义图的边 (控制流)
    workflow.set_entry_point("parser_node")
    workflow.add_edge("parser_node", "ddd_node")
    workflow.add_edge("ddd_node", "risk_node")
    workflow.add_edge("risk_node", END)

    # 4. 编译图，生成可执行的应用
    app = workflow.compile()
    return app

if __name__ == "__main__":
    print("========== 遗留系统重构推演 Agent 启动 ==========\n")
    
    # 初始化输入状态
    initial_state = {
        "repo_url": "git@github.com:legacy-corp/big-ball-of-mud.git",
        "entry_class": "com.legacy.service.OrderFacadeImpl"
    }

    # 运行多 Agent 工作流
    app = build_workflow()
    
    # 流式输出执行过程
    for output in app.stream(initial_state):
        for key, value in output.items():
            print(f"节点 [{key}] 执行完毕。")
            print("-" * 50)
    
    print("\n========== 推演结束，输出最终架构方案 ==========")
    # 实际应用中，这里会将汇总的结果写入 Markdown 文件或推送到工单系统