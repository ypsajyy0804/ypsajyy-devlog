# AI Infra 前置线 · Python 30 天

> 这条线**不替代** mini-Redis，也不进 `present/daily/`。它是每天额外的一段，
> 目标只有一个：把 AI Infra 第零层里你还没有的那块 —— Python —— 补到「能读写训练脚本、数据处理脚本」。
> 依据：`D:\GitHub\AIInfraGuide\docs\guides\模块一-前置知识\第1章-编程语言基础.md`。

## 为什么单独一个目录

`present/daily/YYYY-MM-DD.md` 已经被 mini-Redis 占用，同一天不能放两份同名文件。
所以这条线的施工单放这里：`present/ai-infra/daily/YYYY-MM-DD.md` + 同名 `.docx`。

代码放 `present/code/py/`，和 C/C++/Go 的代码放在一起，审查时从同一个地方看。

## 范围（只做这些，别扩）

| 做 | 不做 |
|---|---|
| guide 第 1 章 §2「从脚本到工程」（2.1–2.9） | §4–§6 的 C++ 部分（12 月 C++ 线自己教） |
| §3「Python 并发与性能分析」（3.1–3.8） | §10 的 C++ 算子实战 |
| §8.1 `venv`（W2 再修环境） | PyTorch / NumPy / 任何第三方包 |
| guide 练习题 1–4 | 练习题 5–10（要 C++ 或 PyTorch） |

**只用标准库。** 本机 `python3 -m venv` 现在不可用（缺 `python3-venv`），PyPI 也不通；
所以 W1 全部用系统 `python3` 跑，不装任何东西。

## 30 天日历（目标，不是欠条）

| 周 | 日期 | 内容 |
|---|---|---|
| W1 | 11-30 ~ 12-05 | 名字与引用、可变与拷贝、作用域与闭包、类与特殊方法、迭代器与生成器、装饰器 |
| W2 | 12-07 ~ 12-12 | 上下文管理器、异常、类型标注与 dataclass、模块与包、`venv` 修复、日志与命令行参数 |
| W3 | 12-14 ~ 12-19 | GIL、threading、multiprocessing、`concurrent.futures`、基准测试 |
| W4 | 12-21 ~ 12-26 | asyncio、cProfile、优化优先级、综合小项目（CSV/JSON 数据管道 + 并发 + 性能报告） |
| 验收 | 12-27 | 三条验收 + 一次复盘 |

周日不排单，留复盘。掉的天顺延、不补 —— 按 `CLAUDE.md`「过期不补」的规矩。

## 每天的结构（固定五段）

1. **全局视角**：今天这块以后在 AI Infra 里被谁用，≤15 行
2. **定向学习**：读 guide 的指定小节（中文，限时），答 1–2 个问题
3. **今天唯一的新概念**：名字 + ≤10 行能跑的例子 + 一个「先猜后跑」的问题
4. **任务 1–3**：写代码，题面写死文件名 / 签名 / 输入 / 逐字输出 / 交付物
5. **交付格式**：规定你交什么

估时按 `任务数 × 20 + 新概念 × 35 + 定向 25` 算，标在每份开头。

## 30 天后的验收（只认这三条）

- **写得出**：带参数的装饰器、上下文管理器、生成器管道，不看资料
- **判得对**：给一个任务，能说清该用线程 / 进程 / asyncio，为什么
- **测得出**：`cProfile` 找出前三热点，优化一处，贴前后数字

「学完」「看过了」不算。

## 生成 docx

```bash
cd /mnt/d/Claude_code/devlog
python3 present/ai-infra/daily/_make.py            # 补齐缺的 docx
python3 present/ai-infra/daily/_make.py 2026-11-30 # 只生成某天
```

生成器复用 `present/daily/_make.py` 的渲染器，支持同样有限的 markdown 子集。
改了 `.md` 要重新跑一次；**不要加 `--force`**，会冲掉你在 Word 里勾过的记录。
