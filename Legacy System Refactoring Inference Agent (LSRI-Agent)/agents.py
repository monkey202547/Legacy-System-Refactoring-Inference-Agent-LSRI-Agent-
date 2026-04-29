from state import RefactorState
from langchain_core.prompts import ChatPromptTemplate
# 假设我们在这里引入了实例化好的 LLM 客户端
# from llm_config import llm 

def probe_parser_agent(state: RefactorState) -> RefactorState:
    print(f"-> [探针 Agent] 正在拉取仓库 {state['repo_url']} 并解析 AST...")
    # 模拟 AST 解析与超长上下文代码阅读
    # 工业界做法：利用 Tree-sitter 生成 AST，将其转化为文本或 Graph 喂给 LLM
    
    mock_ast_topology = {
        "entities": ["Order", "Payment", "Inventory"],
        "call_graph": "OrderController -> OrderService -> PaymentClient"
    }
    mock_flow_chart = "@startuml\nOrder -> Payment: Pay\n@enduml"
    
    return {"ast_topology": mock_ast_topology, "flow_chart": mock_flow_chart}

def ddd_planning_agent(state: RefactorState) -> RefactorState:
    print("-> [DDD Agent] 正在基于 AST 拓扑进行领域驱动设计推演...")
    topology = state.get("ast_topology", {})
    
    # 模拟大模型基于拓扑输出拆分方案
    # prompt = ChatPromptTemplate.from_template("基于以下系统拓扑，给出DDD拆分建议：{topology}")
    # response = llm.invoke(prompt.format(topology=topology))
    
    mock_plan = "建议拆分为：1. 交易域 (Order) 2. 支付域 (Payment)"
    mock_openapi = ["openapi: 3.0.0\ninfo:\n  title: 交易域 API"]
    
    return {"microservice_plan": mock_plan, "openapi_specs": mock_openapi}

def risk_and_transition_agent(state: RefactorState) -> RefactorState:
    print("-> [风控 Agent] 正在审查拆分方案并生成防腐层代码...")
    plan = state.get("microservice_plan", "")
    
    # 模拟大模型评估风险并生成过渡代码
    mock_risk_report = "风险点：交易与支付拆分后，原本地事务失效。建议采用可靠消息最终一致性方案。"
    mock_transition_code = "class OrderPaymentACL:\n    def sync_pay():\n        pass # 双写过渡逻辑"
    
    return {"risk_report": mock_risk_report, "transition_code": mock_transition_code}