# AI Travel Planner · 智能旅行规划助手

基于**多 Agent 协作**的智能旅行规划系统。三个独立 LLM Agent 分工协作——主规划师统筹全局、酒店专家筛选住宿、景点顾问推荐目的地，共同生成包含每日行程、天气预报、酒店推荐和景点图片的完整旅行计划。

<img width="1408" height="768" alt="Gemini_Generated_Image_aw7ofxaw7ofxaw7o" src="https://github.com/user-attachments/assets/53bd883b-8eea-4c55-b035-a1faf77751d6" />
## 多 Agent 架构

```
用户输入（目的地、天数、偏好）
        │
        ▼
┌───────────────────┐
│   主规划 Agent     │  LangChain Agent · 通义千问
│   (Planner)       │  统筹全局，调度子 Agent，整合结果
└───────┬───────┬───┘
        │       │
   ┌────▼──┐ ┌──▼─────┐ ┌──────────┐
   │天气工具│ │酒店Agent│ │景点Agent │
   │高德API │ │高德POI │ │MySQL查询 │
   │        │ │ + LLM  │ │  + LLM   │
   └───────┘ └────────┘ └──────────┘
        │       │          │
        └───────┴─────┬────┘
                      ▼
┌─────────────────────────────────────┐
│  主规划 Agent 整合工具结果            │
│  生成结构化 PlanResult JSON          │
│  输出：行程 + 天气 + 酒店 + 景点图片  │
└─────────────────────────────────────┘
```

### Agent 职责分工

| Agent | 模型 | 职责 |
|---|---|---|
| **主规划 Agent** | 通义千问 | 解析用户需求，调度子 Agent，整合多源数据，生成最终旅行计划 |
| **酒店推荐 Agent** | 通义千问 | 独立 prompt + 决策逻辑，从高德 POI 候选列表中按预算/偏好筛选排序，输出结构化推荐 |
| **景点推荐 Agent** | 通义千问 | 独立 prompt + 决策逻辑，从数据库候选景点中按评分/热度/偏好筛选，输出推荐列表及理由 |

每个子 Agent 拥有独立的 system prompt 和决策边界，不依赖主 Agent 的指令推导，而是基于自身领域知识做独立判断。

## 功能

- **每日精选景点** — 首页随机推荐 10 个高分景点，点击查看详情
- **多 Agent 协作生成行程** — 三个 Agent 分工，生成包含每日活动、地点、时间轴的结构化行程
- **天气摘要** — 根据出发日期查询目的地逐日天气，附带出行建议
- **酒店推荐** — 酒店 Agent 独立筛选，输出含图片、评分、价格、地址及推荐理由的推荐列表
- **景点图片画廊** — 展示推荐景点的实拍图片
- **地图跳转** — 行程中每个活动和酒店旁一键跳转高德地图搜索
- **图片灯箱** — 点击酒店/景点图片放大查看
- **导出 PDF** — 一键打印/导出为 PDF，打印样式自动适配纸张
- **Mock 降级** — 后端不可用时自动降级为模拟数据，前端始终可用

## 技术栈

### 后端

| 组件 | 技术 |
|---|---|
| Web 框架 | FastAPI |
| 异步任务 | Celery + Redis |
| Agent 框架 | LangChain (create_agent) |
| LLM | 通义千问 (DashScope API) |
| 数据库 | MySQL + SQLAlchemy (异步 + 同步) |
| 外部 API | 高德地图（天气、酒店 POI 搜索） |

### 前端

| 组件 | 技术 |
|---|---|
| 框架 | Vue 3 (Composition API) |
| 构建 | Vite |
| 路由 | Vue Router 5 |
| 样式 | Tailwind CSS |
| HTTP | Axios |
| 图标 | Lucide Vue Next |

## 项目结构

```
agent_porject/
├── backend/app/
│   ├── main.py                     # FastAPI 入口，CORS，路由注册
│   ├── core/
│   │   ├── config.py               # 配置管理（环境变量）
│   │   ├── database.py             # 异步数据库连接
│   │   └── celery_app.py           # Celery 实例
│   ├── model/
│   │   └── attration.py            # Attraction 数据模型 (SQLAlchemy)
│   ├── router/
│   │   ├── travel.py               # /api/travel/* 旅行计划路由
│   │   └── attraction.py           # /api/attraction/* 景点路由
│   ├── services/
│   │   ├── agent_services_plan.py  # 主规划 Agent（LangChain + LLM）
│   │   ├── travel_generator.py     # 计划生成器封装
│   │   ├── travel_tasks.py         # Celery 任务定义
│   │   ├── attractions.py          # 景点查询服务
│   │   └── tongyi_client.py        # 通义千问 LLM 客户端
│   ├── tools/
│   │   ├── weather_tool.py         # 天气查询工具（高德 API）
│   │   ├── hotel_tool.py           # 酒店推荐 Agent（高德 POI + LLM）
│   │   └── attraction_tool.py      # 景点推荐 Agent（MySQL + LLM）
│   └── plan_result_schema.py       # Pydantic 数据模型
├── backend/spider/                 # 景点数据采集脚本
├── front/vue-project/src/
│   ├── App.vue                     # 根组件
│   ├── main.js                     # 入口
│   ├── router/index.js             # 路由配置
│   ├── api/index.js                # API 层 + Mock 数据
│   ├── views/
│   │   ├── Home.vue                # 主页（景点推荐）
│   │   ├── Agent.vue               # 旅行规划助手
│   │   └── Detail.vue              # 景点详情
│   └── components/
│       └── SiteHeader.vue          # 全局导航栏
└── .gitignore
```

## API 端点

| 方法 | 路径 | 说明 |
|---|---|---|
| GET | `/api/attraction/recommend` | 随机推荐 10 个景点 |
| GET | `/api/attraction/detail/{id}` | 景点详情 |
| POST | `/api/travel/generate` | 提交旅行计划生成任务，返回 `task_id` |
| GET | `/api/travel/tasks/{task_id}` | 查询 Celery 任务状态和结果 |

## 数据流

```
用户输入（目的地、天数、偏好）
    ↓
POST /api/travel/generate → Celery 任务入队
    ↓
Celery Worker 启动主规划 Agent
    ├── 调用天气工具 → 高德天气 API → 返回结构化天气数据
    ├── 调用酒店 Agent → 高德 POI 搜索 → 酒店 Agent (LLM) 筛选排序 → 推荐列表
    └── 调用景点 Agent → MySQL 查询候选 → 景点 Agent (LLM) 筛选排序 → 推荐列表
    ↓
主规划 Agent 整合三个工具的结果 → 生成 PlanResult JSON
    ↓
前端轮询 GET /api/travel/tasks/{task_id} → 获取结果
    ↓
渲染：行程卡片 + 天气摘要 + 酒店推荐 + 景点图片画廊
```

## 快速开始

### 环境要求

- Python 3.11+
- Node.js 18+
- MySQL 8.0+
- Redis 6.0+

### 1. 后端

```bash
cd backend/app

# 创建虚拟环境
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate

# 安装依赖
pip install -r requirements.txt

# 配置环境变量（复制 .env.example 为 .env 并填写）
cp .env.example .env

# 启动 FastAPI
uvicorn main:app --host 127.0.0.1 --port 8000 --reload

# 另开终端，启动 Celery Worker (Windows 需加 --pool=solo)
celery -A core.celery_app worker --loglevel=info --pool=solo
```

### 2. 前端

```bash
cd front/vue-project

# 安装依赖
npm install

# 启动开发服务器
npm run dev
```

### 3. 环境变量

`backend/app/.env`:

```env
DASHSCOPE_API_KEY=    # 通义千问 API Key
GAODE_API_KEY=        # 高德地图 API Key
WEATHER_API_URL=      # 高德天气 API 地址
MAP_API_URL=          # 高德 POI 搜索 API 地址
ASYNC_DATABASE_URL=   # 异步数据库连接串
SYNC_DATABASE_URL=    # 同步数据库连接串
```

### 4. 数据库

景点数据表 `attractons` 需提前建好，可用 `backend/spider/` 下的脚本从高德 API 采集。


ps:前端由Claude Code生成
<img width="1823" height="870" alt="屏幕截图 2026-05-02 212805" src="https://github.com/user-attachments/assets/04cde253-62e2-4627-b962-0e3871b84a88" />

<img width="1840" height="894" alt="屏幕截图 2026-05-02 212536" src="https://github.com/user-attachments/assets/9ae190a8-840b-45c8-bcf9-9966e44e26ca" />


<img width="1864" height="901" alt="屏幕截图 2026-05-02 212521" src="https://github.com/user-attachments/assets/d8f791f4-67bd-4197-a3a5-6c37ec0419a6" />


