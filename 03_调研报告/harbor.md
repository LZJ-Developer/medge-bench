## Assistant (Build · GLM-5.1 · 22.2s)

以下是 **Harbor** 项目的梳理：

## 项目定位

Harbor 是由 [Terminal-Bench](https://www.tbench.ai) 团队创建的**AI Agent 评估与优化框架**，用于在容器环境中评测、优化 Agent 和语言模型。

## 核心概念（6 个）

| 概念 | 说明 |
|------|------|
| **Task** | 单个评测任务 = 指令(`instruction.md`) + 容器环境(`Dockerfile`) + 测试脚本(`test.sh`) + 配置(`task.toml`) |
| **Dataset** | Task 的集合，对应一个 benchmark（如 SWE-Bench、Terminal-Bench-2.0），可通过注册表分发 |
| **Agent** | 完成任务的程序，分为 External Agent（`BaseAgent`）和 Installed Agent（`BaseInstalledAgent`），内置 Claude Code、Codex CLI、OpenHands 等 |
| **Container Environment** | Docker 容器沙箱，支持 Daytona/Modal/E2B/Runloop/Tensorlake 等云提供商，通过 `BaseEnvironment` 接口统一交互 |
| **Trial** | Agent 对一个 Task 的一次尝试（rollout），产出 reward |
| **Job** | 一组 Trial 的集合，可跨多 dataset/agent/model 并行运行 |

## 任务格式结构

```
task/
├── instruction.md       # 任务指令
├── task.toml            # 配置与元数据（schema_version, task, verifier, agent, environment 等）
├── environment/
│   └── Dockerfile       # 容器环境定义
├── solution/
│   └── solve.sh         # 参考解法（可选，供 Oracle agent 验证）
└── tests/
    ├── test.sh          # 验证脚本，输出 reward.txt 或 reward.json
    └── ...              # 测试依赖
```

## 关键特性

- **网络策略**：支持 `public` / `no-network` / `allowlist`，可按阶段（agent/verifier）独立配置
- **Verifier 环境**：支持 shared（共享 agent 容器）和 separate（独立验证容器）两种模式
- **多步骤任务**：Task 可拆分为多个顺序步骤，每步有独立指令、测试和验证环境
- **资源声明**：`task.toml` 中可声明 CPU、内存、存储、GPU、TPU 需求
- **MCP Server 支持**：任务环境中可配置 MCP 服务器
- **Windows 容器**：支持 `[environment].os = "windows"`
- **Reward Kit**：支持多标准评分、聚合和 LLM 评判

## 典型用法

```bash
# 安装
uv tool install harbor

# 本地运行 Terminal-Bench-2.0
harbor run --dataset terminal-bench@2.0 --agent claude-code --model anthropic/claude-opus-4-1 --n-concurrent 4

# 云端大规模并行（Daytona）
harbor run --dataset terminal-bench@2.0 --agent claude-code --model anthropic/claude-opus-4-1 --n-concurrent 100 --env daytona

# 运行本地任务
harbor run -p "<path/to/task>" -a "<agent>" -m "<model>"

# 自定义 Agent
harbor run -d "<dataset>" --agent-import-path path.to.agent:SomeAgent
```

## 总结

Harbor 是一个模块化的 Agent eval 框架，核心思路是：**将评测任务标准化为「指令+容器+验证脚本」三元组**，通过统一的接口对接各种 Agent 和沙箱环境，支持大规模并行评测和 RL 优化流程。

---

