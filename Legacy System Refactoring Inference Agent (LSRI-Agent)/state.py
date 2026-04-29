from typing import TypedDict, List, Dict, Any

# 定义多 Agent 协作时流转的全局状态黑板
class RefactorState(TypedDict):
    repo_url: str                # 输入：旧系统代码仓库地址
    entry_class: str             # 输入：核心入口类
 
    # 探针 Agent 的输出
    ast_topology: Dict[str, Any] # 提取的代码调用拓扑与业务实体
    flow_chart: str              # PlantUML 流程图
 
    # DDD 推演 Agent 的输出
    microservice_plan: str       # 微服务拆分建议
    openapi_specs: List[str]     # 拆分后的 API 契约草案
 
    # 风控 Agent 的输出
    risk_report: str             # 分布式事务风险评估
    transition_code: str         # 绞杀者模式双写/防腐层代码