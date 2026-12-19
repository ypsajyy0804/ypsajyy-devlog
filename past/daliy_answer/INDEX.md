# 作答索引

> 一句话：**这 33 份 `.txt` 是每天的作业原始记录。** 文件名 = `作答日期 + 主题`，按名称排序就是按日期排序。
> 想不起来哪天学的什么 → 扫这张表；记得关键词 → `Ctrl+F` 搜「主题」列（如「哈希表」「段错误」）。
> 最右一列「原名」是 2026-11-22 重命名前的名字，旧日志里引用的就是它。

**怎么用这张表**

1. 找到日期 → 点「作答」→ 读你当时写的东西
2. 想动环境 / 看代码 → 点「源码」
3. 想知道那天到底布置了什么、验收标准是什么 → 点「施工单」

**两个坑，先说清**

- **文件名日期 = 你交作业那天，不一定是施工单的日子。** 迟交的时候两者会差几天（例：`2026-10-31 顺序栈` 对应的是 `2026-10-31` 单子；但 `10-13` 单子的 A02/A03 返工记在了 `2026-10-14` 那份里）。
- **标签是 Claude 读原文归纳的，不是你写的。** 觉得哪个不准，直接改文件名，再回来改这一行。

---

| 日期 | 主题 | 任务 | 源码 | 施工单 | 作答 | 原名 |
|---|---|---|---|---|---|---|
| 2026-10-14 | 字符串字面量与段错误 | A02 A03 B01（含 10-13 的返工） | [A03.c](../../present/code/c/A03.c) [B01.c](../../present/code/c/B01.c) | [10-14](../../present/daily/2026-10-14.md) | [作答](2026-10-14%20字符串字面量与段错误.txt) | `10.14.txt` |
| 2026-10-15 | gdb 定位段错误 | B01 A02 | [B01.c](../../present/code/c/B01.c) [A02.c](../../present/code/c/A02.c) | [10-15](../../present/daily/2026-10-15.md) | [作答](2026-10-15%20gdb%20定位段错误.txt) | `10.15.txt` |
| 2026-10-17 | HTTP 状态码与后端链路 | B02 B05 | —（`B02.c` 已不在磁盘） | [10-17](../../present/daily/2026-10-17.md) | [作答](2026-10-17%20HTTP%20状态码与后端链路.txt) | `10.17.txt` |
| 2026-10-18 | 文件权限与双向链表 | B05 B06 | [B05.c](../../present/code/c/B05.c) [B06.c](../../present/code/c/B06.c) | [10-18](../../present/daily/2026-10-18.md) | [作答](2026-10-18%20文件权限与双向链表.txt) | `10.18.txt` |
| 2026-10-19 | 指针步长与数组下标 | — | [temp.c](../../present/code/c/temp.c) | [10-19](../../present/daily/2026-10-19.md) | [作答](2026-10-19%20指针步长与数组下标.txt) | `10.19.txt` |
| 2026-10-20 | size 与 capacity | — | —（概念题，无源码） | [10-20](../../present/daily/2026-10-20.md) | [作答](2026-10-20%20size%20与%20capacity.txt) | `10.20.txt` |
| 2026-10-21 | man 手册分区 | — | —（概念题，无源码） | [10-21](../../present/daily/2026-10-21.md) | [作答](2026-10-21%20man%20手册分区.txt) | `10.21.txt` |
| 2026-10-22 | ASan 栈越界与野指针 | P04a P04b B06 | [P04a.c](../../present/code/c/P04a.c) [P04b.c](../../present/code/c/P04b.c) [asan_demo.c](../../present/code/c/asan_demo.c) | [10-22](../../present/daily/2026-10-22.md) | [作答](2026-10-22%20栈越界与野指针.txt) | `10.22.txt` |
| 2026-10-23 | Java 异常与 Spring 启动 | Java 日 | [Order.java](../../present/code/java/Order.java) [Hello.java](../../present/code/java/Hello.java) | [10-23](../../present/daily/2026-10-23.md) | [作答](2026-10-23%20Java%20异常与%20Spring%20启动.txt) | `10.23.txt` |
| 2026-10-23 | ① MySQL 连接被拒 | Java 日 | [book-demo](../../present/code/java/projacts/book-demo/) | [10-23](../../present/daily/2026-10-23.md) | [作答](2026-10-23%20MySQL%20连接被拒.txt) | `10.23数据库连接失败报错.txt` |
| 2026-10-23 | ② Public Key Retrieval 报错 | Java 日 | [book-demo](../../present/code/java/projacts/book-demo/) | [10-23](../../present/daily/2026-10-23.md) | [作答](2026-10-23%20Public%20Key%20Retrieval%20报错.txt) | `10.23数据库连接失败报错——2.txt` |
| 2026-10-23 | ③ Access denied 密码错 | Java 日 | [book-demo](../../present/code/java/projacts/book-demo/) | [10-23](../../present/daily/2026-10-23.md) | [作答](2026-10-23%20MySQL%20Access%20denied.txt) | `10.23数据库连接失败报错——3.txt` |
| 2026-10-23 | ④ MySQL 连接成功 | Java 日 | [book-demo](../../present/code/java/projacts/book-demo/) | [10-23](../../present/daily/2026-10-23.md) | [作答](2026-10-23%20MySQL%20连接成功.txt) | `10.23数据库连接成功.txt` |
| 2026-10-24 | realloc 语义与进程状态 | V03 V04 | [V03.c](../../present/code/c/V03.c) [V04.c](../../present/code/c/V04.c) | [10-24](../../present/daily/2026-10-24.md) | [作答](2026-10-24%20realloc%20与进程状态.txt) | `10-24.txt` |
| 2026-10-25 | Valgrind 泄漏排查 | vector checkpoint | [vector.c](../../present/code/c/vector.c) [checkpoint_W4.c](../../present/code/c/checkpoint_W4.c) | [10-25](../../present/daily/2026-10-25.md) | [作答](2026-10-25%20Valgrind%20泄漏排查.txt) | `10.25.txt` |
| 2026-10-26 | curl 调后端接口 | Java 日 | [BookController.java](../../present/code/java/projacts/book-demo/src/main/java/com/environment/test/BookController.java) | [10-26](../../present/daily/2026-10-26.md) | [作答](2026-10-26%20curl%20调后端接口.txt) | `10.26.txt` |
| 2026-10-27 | 数组指针与 grep 重定向 | P06 | [P06.c](../../present/code/c/P06.c) | [10-27](../../present/daily/2026-10-27.md) | [作答](2026-10-27%20数组指针与%20grep%20重定向.txt) | `10.27.txt` |
| 2026-10-29 | 循环链表与 HTTP 状态码 | C01 | [C01.c](../../present/code/c/C01.c) | [10-29](../../present/daily/2026-10-29.md) | [作答](2026-10-29%20循环链表与%20HTTP%20状态码.txt) | `10.29.txt` |
| 2026-10-31 | 顺序栈 push-pop | S01 | [S01.c](../../present/code/ds/S01.c) | [10-31](../../present/daily/2026-10-31.md) | [作答](2026-10-31%20顺序栈%20push-pop.txt) | `10.31.txt` |
| 2026-11-01 | strlen 与栈越界（ASan） | S02 | [S02.c](../../present/code/c/S02.c) | [11-01](../../present/daily/2026-11-01.md) | [作答](2026-11-01%20strlen%20与栈越界.txt) | `11.1.txt` |
| 2026-11-02 | fgets 与括号匹配 | S03 F01 | [S03.c](../../present/code/ds/S03.c) [F01.c](../../present/code/c/F01.c) | [11-02](../../present/daily/2026-11-02.md) | [作答](2026-11-02%20fgets%20与括号匹配.txt) | `11.2IO流.txt` |
| 2026-11-04 | 编译链接与 Makefile | 工程化 | [vec.c](../../present/code/c/vec.c) [Makefile](../../present/code/c/Makefile) | [11-04](../../present/daily/2026-11-04.md) | [作答](2026-11-04%20编译链接与%20Makefile.txt) | `11.4.txt` |
| 2026-11-06 | 二级指针与 const | M01 M02 | [levels.c](../../present/code/c/levels.c) [M01.c](../../present/code/c/M01.c) [badconst.c](../../present/code/c/badconst.c) | [11-06](../../present/daily/2026-11-06.md) | [作答](2026-11-06%20二级指针与%20const.txt) | `11.6.txt` |
| 2026-11-07 | 函数指针与 qsort | FP01 FP02 | [fptr.c](../../present/code/c/fptr.c) [FP01.c](../../present/code/c/FP01.c) [FP02.c](../../present/code/c/FP02.c) | [11-07](../../present/daily/2026-11-07.md) | [作答](2026-11-07%20函数指针与%20qsort.txt) | `11.7.txt` |
| 2026-11-08 | static 与 extern 链接属性 | 关门日 | [sa.c](../../present/code/c/sa.c) [sb.c](../../present/code/c/sb.c) [static_local.c](../../present/code/c/static_local.c) | [11-08](../../present/daily/2026-11-08.md) | [作答](2026-11-08%20static%20与%20extern.txt) | `11.8.txt` |
| 2026-11-09 | 结构体内存对齐 | pad layout pack | [pad.c](../../present/code/c/pad.c) [layout.c](../../present/code/c/layout.c) [pack.c](../../present/code/c/pack.c) | [11-09](../../present/daily/2026-11-09.md) | [作答](2026-11-09%20结构体内存对齐.txt) | `11.9.txt` |
| 2026-11-10 | 位运算与补码 | bits flags | [bits.c](../../present/code/c/bits.c) [flags.c](../../present/code/c/flags.c) | [11-10](../../present/daily/2026-11-10.md) | [作答](2026-11-10%20位运算与补码.txt) | `11.10.txt` |
| 2026-11-13 | 宏与条件编译 | 宏 | [macro_op.c](../../present/code/c/macro_op.c) [check.c](../../present/code/c/check.c) | [11-13](../../present/daily/2026-11-13.md) | [作答](2026-11-13%20宏与条件编译.txt) | `11.13.txt` |
| 2026-11-14 | 二进制记录文件 | recdb textdb | [recdb.c](../../present/code/c/recdb.c) [recdb2.c](../../present/code/c/recdb2.c) [textdb.c](../../present/code/c/textdb.c) | [11-14](../../present/daily/2026-11-14.md) | [作答](2026-11-14%20二进制记录文件.txt) | `11.14.txt` |
| 2026-11-15 | Makefile 增量构建 | recdb_proj | [recdb_proj/](../../present/code/c/recdb_proj/) | [11-15](../../present/daily/2026-11-15.md) | [作答](2026-11-15%20Makefile%20增量构建.txt) | `11.15.txt` |
| 2026-11-16 | 哈希表桶与 key 泄漏 | ht | [ht.c](../../present/code/c/ht.c) [bucket.c](../../present/code/c/bucket.c) | [11-16](../../present/daily/2026-11-16.md) | [作答](2026-11-16%20哈希表桶与%20key%20泄漏.txt) | `11.16.txt` |
| 2026-11-21 | 哈希表删除节点 | ht | [ht.c](../../present/code/c/ht.c) [del_head.c](../../present/code/c/del_head.c) | [11-21](../../present/daily/2026-11-21.md) | [作答](2026-11-21%20哈希表删除节点.txt) | `11.21.txt` |
| 2026-11-22 | 哈希表扩容 rehash | ht | [ht.c](../../present/code/c/ht.c) [resize_calc.c](../../present/code/c/resize_calc.c) | [11-22](../../present/daily/2026-11-22.md) | [作答](2026-11-22%20哈希表扩容%20rehash.txt) | `11.22.txt` |
| 2026-11-23 | mini-Redis M1 D1 骨架与字典 | dict | [mini-redis/](../../present/code/c/mini-redis/) | [11-23](../../present/daily/2026-11-23.md) | [作答](2026-11-23%20mini-redis%201%20day.txt) | — |
| 2026-11-24 | mini-Redis M1 D2 REPL 与分发 | cmd | [mini-redis/](../../present/code/c/mini-redis/) | [11-24](../../present/daily/2026-11-24.md) | [作答](2026-11-24%20mini-redis%202%20day.txt) | — |
| 2026-11-27 | mini-Redis M1 D3 gdb 与超长行 | cmd | [mini-redis/](../../present/code/c/mini-redis/) | [11-27](../../present/daily/2026-11-27.md) | [作答](2026-11-27%20mini-redis%203%20day.txt) | — |
| 2026-11-28 | mini-Redis M1 D4 测试程序与 ASan | dict | [test_dict.c](../../present/code/c/mini-redis/tests/test_dict.c) | [11-28](../../present/daily/2026-11-28.md) | [作答](2026-11-28%20mini-redis%204%20day.txt) | — |
| 2026-11-29 | mini-Redis M1 D5 扩容 rehash | dict | [dict.c](../../present/code/c/mini-redis/src/dict.c) | [11-29](../../present/daily/2026-11-29.md) | [作答](2026-11-29%20mini-redis%205%20day.txt) | — |
| 2026-11-30 | mini-Redis M1 D6 命令层测试 | cmd | [test_cmd.c](../../present/code/c/mini-redis/tests/test_cmd.c) | [11-30](../../present/daily/2026-11-30.md) | [作答](2026-11-30%20mini-redis%206%20day.txt) | — |
| 2026-12-02 | mini-Redis M1 D7 验收脚本与结项 | accept.sh | [accept.sh](../../present/code/c/mini-redis/tests/accept.sh) | [12-02](../../present/daily/2026-12-02.md) | [作答](2026-12-02%20mini-redis%207%20day.txt) | — |
| 2026-12-04 | mini-Redis M2 D8 socket 上手 | echo_server | [echo_server.c](../../present/code/c/mini-redis/tests/echo_server.c) [portorder.c](../../present/code/c/mini-redis/tests/portorder.c) | [12-04](../../present/daily/2026-12-04.md) | [作答](2026-12-04%20mini-redis%208%20day.txt) | — |
| 2026-12-08 | mini-Redis M2 D9 socket 搬进 net.c | net_listen net_accept | [net.c](../../present/code/c/mini-redis/src/net.c) [net.h](../../present/code/c/mini-redis/src/net.h) | [12-08](../../present/daily/2026-12-08.md) | [作答](2026-12-08%20mini-redis%209%20day.txt) | — |
| 2026-12-09 | mini-Redis M2 D10 RESP 解析与应答 | resp_write resp_parse_cmd resp_error | [resp.c](../../present/code/c/mini-redis/src/resp.c) [resp.h](../../present/code/c/mini-redis/src/resp.h) [test_resp.c](../../present/code/c/mini-redis/tests/test_resp.c) | [12-09](../../present/daily/2026-12-09.md) | [作答](2026-12-09%20mini-redis%2010%20day.txt) | `2016-12-09 mini-redis 10 day.txt` |
| 2026-12-12 | mini-Redis M2 D11 连接层与服务器模式 | Conn conn_read_cmd rtype main 三模式 | [main.c](../../present/code/c/mini-redis/src/main.c) [net.c](../../present/code/c/mini-redis/src/net.c) [net.h](../../present/code/c/mini-redis/src/net.h) [cmd.c](../../present/code/c/mini-redis/src/cmd.c) [resp.c](../../present/code/c/mini-redis/src/resp.c) [test_conn.c](../../present/code/c/mini-redis/tests/test_conn.c) | [12-12](../../present/daily/2026-12-12.md) | [作答](mini-redis/2026-12-12%20mini-redis%2011%20day.txt) | — |
| 2026-12-17 | mini-Redis M2 D12 验收与收尾 | 协议错误 分段发 redis-cli valgrind | [resp.c](../../present/code/c/mini-redis/src/resp.c) [net.c](../../present/code/c/mini-redis/src/net.c) [main.c](../../present/code/c/mini-redis/src/main.c) [M2.md](../../present/code/c/mini-redis/docs/M2.md) | [12-16](../../present/daily/2026-12-16.md) | [作答](mini-redis/2026-12-17%20mini-redis%2012%20day.txt) | `2026-12-17 mini-redis 11 day.txt` |

---

## 维护规则（2026-11-22 起）

**每天收作业时，做两件事：**

1. 把当天的作答文件命名为 `YYYY-MM-DD 主题.txt`（例：`2026-11-23 M1 日志解析.txt`）
2. 在本表末尾追加一行：日期 / 主题 / 任务编号 / 源码 / 施工单 / 作答

**主题怎么写**：具体到能区分不同天。「C 练习」不合格，「哈希表扩容 rehash」合格。
**一个文件一个主题**。一天做了两件不相干的事（像 10-23 的 Java + MySQL），拆成两个文件、两行。
