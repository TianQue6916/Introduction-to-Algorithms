# Introduction to Algorithms: 6.006

## <span style="color:#2471a3;font-weight:bold;">[lecture]</span> <span style="color:#c0392b">Lecture 17: Dynamic Programming, Part 3 — APSP, Parenthesization, Piano（动态规划第三讲：全源最短路径、括号化、钢琴指法）</span>

Massachusetts Institute of Technology
Instructors: Erik Demaine, Jason Ku, and Justin Solomon

> <span style="color:#7f8c8d;">MIT 6.006 Spring 2020, Lecture 17 讲义（对应视频：Dynamic Programming, Part 3）</span>

---

## <span style="color:#2471a3;font-weight:bold;">[section]</span> <span style="color:#c0392b">Dynamic Programming Steps（SRT BOT 六步法回顾）</span>

本讲是 dynamic programming（动态规划）四讲中的**第三讲**。🎥 *Demaine 开场点明*："We are over halfway through into lecture three of four."（翻译：我们已经过半程，现在是四讲中的第三讲。） *上一讲末尾提到的 subproblem constraints and expansion（子问题约束与扩展）是本讲的主线——上讲的取硬币双人游戏把子问题翻倍（「我先手 / 你先手」两个版本），今天会看到更多这类例子。*

先快速回顾 SRT BOT 框架的六步：

**Step 1: Subproblem definition（子问题定义）**——子问题 $x \in X$：

- 用参数描述子问题的含义
- 通常取输入的 subsets（子集）：sequences（序列）的 prefixes（前缀）、suffixes（后缀）、contiguous substrings（连续子串）
- 对多个输入，常取各子集空间的 product（笛卡尔积）
- 常记录 partial state（部分状态）：通过递增辅助变量来扩展子问题

**Step 2: Relate subproblem solutions recursively（递归关联子问题解）**

```math
x(i) = f(x(j), \ldots) \quad \text{for one or more } j < i
```

- 找出关于子问题解的一个 question（问题）：如果知道它的答案，就能把当前子问题归约为更小的子问题
- 对问题的所有可能答案做 locally brute-force（局部暴力枚举）

**Step 3: Topological order（拓扑序）**——论证递推关系是无环的，子问题构成 DAG（有向无环图）

**Step 4: Base cases（基础情形）**

- 给出所有（可达的）独立子问题的解——递推关系在这些子问题上不再适用

**Step 5: Original problem（原问题）**

- 说明如何从子问题的解计算原问题的解
- 可能要用 parent pointers（父指针）恢复实际方案，而不只是目标函数值

**Step 6: Time analysis（时间分析）**

$\sum_{x \in X} \text{work}(x)$，或若对所有 $x \in X$ 都有 $\text{work}(x) = O(W)$，则总时间为 $|X| \cdot O(W)$

- $\text{work}(x)$ 度量递推中的非递归工作量；递归调用视为 $O(1)$ 时间

<!-- 并自 LNotes_17（v1 紧凑版）：L10-L26 -->
1. Subproblem definition：subproblem $x \in X$。
   - 用文字、以 parameters 的形式描述一个 subproblem 的含义。
   - 常常取 input 的 subsets：序列的 prefixes、suffixes、contiguous substrings。
   - 常常把多个 input 上的可能 subsets 相乘。
   - 常常记录 partial state：通过递增某些 auxiliary variables 来增加 subproblems。
2. Relate subproblem solutions recursively：$x(i) = f(x(j), \dots)$，其中 $j < i$（可有一个或多个）。
   - 找出一个关于 subproblem solution 的问题：只要知道它的答案，就能把该 subproblem reduce 到更小的 subproblem(s)。
   - 对该问题的所有可能答案做 local brute-force。
3. Topological order：论证 relation 无环、subproblems 构成 DAG。
4. Base cases：
   - 对所有（可达的）独立 subproblems 给出解，即 relation 失效处。
5. Original problem：
   - 说明如何由 subproblem(s) 的解算出 original problem 的解。
   - 可能要用 parent pointers 还原真正的 solution，而不仅是 objective function 的值。
6. Time analysis：
   - $\sum_{x \in X} \text{work}(x)$；若对所有 $x \in X$ 有 $\text{work}(x) = O(W)$，则为 $|X| \cdot O(W)$。
   - $\text{work}(x)$ 度量 relation 中的 nonrecursive work；把 recursions 视为花费 $O(1)$ 时间。

### <span style="color:#2471a3;font-weight:bold;">[recall]</span> <span style="color:#c0392b">Recall: DAG Shortest Paths（回顾：DAG 最短路径，L15）</span>

- Subproblems（子问题）：对所有 $v \in V$，求 $\delta(s, v)$
- Relation（递推关系）：

```math
\delta(s, v) = \min\{\delta(s, u) + w(u, v) \mid u \in \text{Adj}^-(v)\} \cup \{\infty\}
```

- Topological order（拓扑序）：$G$ 的拓扑序

> <span style="color:#7f8c8d;">L15（DAG Shortest Paths），见 lec15-recursive-algorithms.bilingual.md</span>

> <span style="color:#1e8449;font-weight:bold;">[note] Note（译者注）:</span> 这一条要回答的设计问题是：同一套动作连续解决四个互不相干的问题，共同点在哪。答案在缺口上——每个问题的递推都缺一个坐标，补上它，依赖关系就从「有环」或「差一位」变成「严格递减」。先把四个缺口摊平，再说明为什么补坐标永远补得动。
>
> 四个缺口的样子。Bellman-Ford（贝尔曼-福特）缺的是「无环」：单看顶点，$\delta(s,v)$ 要用 $\delta(s,u)$，而 $u$ 可能又绕回 $v$，递推成环；补「已用边数 $k$」后依赖变成 $\delta_k \to \delta_{k-1}$。Floyd–Warshall（弗洛伊德-沃舍尔）缺的是「中间点有界」：路径可以任意绕，补「中间顶点编号 $\le k$」后转移降到两个常数分支。Arithmetic Parenthesization（算术括号化）缺的是「符号」：乘法会翻转大小顺序，补 $\{\min,\max\}$ 这一位。Piano Fingering（钢琴指法）缺的是「边界状态」：转到下一段要算过渡难度 $d$，就得知道下一段的起始手指，补 $f$。
>
> | 问题 | 补的坐标 | 扩展倍数 | 复杂度 |
> | --- | --- | --- | --- |
> | Bellman-Ford | 「至多 $k$ 条边」 | $\times O(V)$ | 单源 $O(VE)$ |
> | Floyd–Warshall | 「中间点编号 $\le k$」 | $\times O(V)$ | $O(V^3)$ |
> | Parenthesization | $\min$ 与 $\max$ 双值 | $\times 2$ | $O(n^3)$ |
> | Piano Fingering | 起始手指 $f$ | $\times F=5$ | $\Theta(nF^2)$ |
>
> 读表的第一层心法：扩展倍数只要是 polynomial（多项式）的，总时间仍是多项式的。写成乘法更清楚：总时间 = 子问题数 × 每个子问题的工作量；补一个坐标只在第一个因子上乘一个多项式因子，第二个因子通常不变、有时还变小——Floyd–Warshall 就是从每个子问题枚举 $O(E)$ 条入边降到只比两个数。
>
> 第二层心法更值得盯：四次扩展的维度全部落在「输入已经给定的量」上，即 $|V|$、$n$、常数 2、$F=5$，没有一次去扩「答案本身的取值个数」。这就是 polynomial（多项式）与 exponential（指数）的分界线：多项式因子乘上去还是多项式，指数因子乘上去立刻爆炸。这条判据在后面 Guitar 与「同时多音符」两节会以 $F^{T}$ 的形态撞墙，那时你会看到同一个模板在两边的分界线上停住。
>
> 把「分层」画出来最直观。取三顶点 $s,a,b$，边 $s\to a$ 权 4、$a\to b$ 权 $-2$、$b\to a$ 权 3、$s\to b$ 权 5；第 $k$ 层只从第 $k-1$ 层取值，箭头一律朝下：
>
> `k=0:  s=0   a=∞    b=∞`
> `k=1:  s=0   a=4    b=5`
> `k=2:  s=0   a=4    b=2`
> `k=3:  s=0   a=4    b=2`
>
> 三列乘三行共 $(|V|+1)\cdot|V| = 12$ 个子问题。同一个图在 L15 的 DAG shortest paths（DAG 最短路径）里只有 3 个子问题，代价是不许有环。12 与 3 的差，就是「人为造无环」付的存储价。
>
> 跨课程连接有两处。其一是 CSAPP 第 6 章的多级存储层次：L1 未命中问 L2，L2 未命中问 L3 与主存，每一级只向下级要数，绝不横向互问——这与「第 $k$ 层只依赖第 $k-1$ 层」结构同构，把它读成同一张分层依赖图毫无违和。区别在动机：cache（高速缓存）复制数据是为了让平均访问延迟贴近最快一级，是硬件对 locality（局部性）的自动利用；这里复制状态是为了把环掰直、让 topological order（拓扑序，即 6.042J 图论里 DAG 顶点的线性排序）存在，是算法设计者手工付的存储代价。其二是 6.042J 的 topological order（拓扑序）：那里的拓扑序是图给定之后「算出来」的，需要对图跑排序；这里的拓扑序是「按 $k$ 递增」直接指定的，先有次序再有依赖图，一个排序算法都不用跑。
>
> 与 6.046J 的框架对照着看，会发现两边是同一件事的两种切法。CLRS §15.3 把 DP 拆成四步：刻画最优解结构、递归定义最优值、自底向上计算、构造最优解；SRT BOT 是六步，多出的两处正是它的取舍——把「拓扑序」单列成一步，把「时间分析」单列成一步。多列拓扑序，是因为讲义把「递推无环」当作必须显式论证的义务，而书里把它藏在「自底向上」的遍历次序里，写代码时想不起来就是死循环；多列时间分析，是因为讲义要你按「子问题数 × 每个子问题的工作量」现算，而书里把它放在子问题图一节统一处理。换句话说，SRT BOT 不是另一套方法，是把 CLRS 里隐含的两条检查项提到了台面上。
>
> 一句话收束：subproblem expansion（子问题扩展）不是四招，是一招——缺什么就让什么成为坐标，只要新坐标的取值范围是输入的 polynomial（多项式）函数。下一节的 Bellman-Ford 是这招的第一帧慢镜头。

<!-- 并自 LNotes_17（v1 紧凑版）：L30 -->
- Subproblems：所有 $v \in V$ 的 $\delta(s, v)$。

---

## <span style="color:#2471a3;font-weight:bold;">[section]</span> <span style="color:#c0392b">Single-Source Shortest Paths Revisited（重访单源最短路径）</span>

🎥 *Demaine 预告*："Today we'll see a bunch more examples of this idea [subproblem expansion]."（翻译：今天我们会看到这个想法（子问题扩展）的更多例子。）

**1. Subproblems（子问题）**

- **扩展子问题，加入更多信息来使递推无环！**（这是我们已经见过的子问题扩展的一个实例）
- $\delta_k(s, v)$ = 从 $s$ 到 $v$ 最多使用 $k$ 条边的路径的最小权重
- 对所有 $v \in V$ 和 $0 \le k \le |V|$

**2. Relate（递推）**

- 猜测从 $s$ 到 $v$ 最短路径上的最后一条边 $(u, v)$
- $\delta_k(s, v) = \min\{\delta_{k-1}(s, u) + w(u, v) \mid (u, v) \in E\} \cup \{\delta_{k-1}(s, v)\}$

**3. Topological order（拓扑序）**

- 递增 $k$：子问题只依赖 $k$ 严格更小的子问题

**4. Base（基础情形）**

- $\delta_0(s, s) = 0$，且对 $v \ne s$，$\delta_0(s, v) = \infty$（不能走任何边）
- （画子问题图）

**5. Original problem（原问题）**

- 若存在有限最短路径，则 $\delta(s, v) = \delta_{|V|-1}(s, v)$
- 否则某个 $\delta_{|V|}(s, v) < \delta_{|V|-1}(s, v)$，说明路径含 negative-weight cycle（负权环）
- 可记录 parent pointers（父指针）指向使递推取到最小值的子问题

**6. Time（时间）**

- 子问题数量：$|V| \times (|V| + 1)$
- 子问题 $\delta_k(s, v)$ 的工作量：$O(\text{deg}_{\text{in}}(v))$

```math
\sum_{k=0}^{|V|} \sum_{v \in V} O(\text{deg}_{\text{in}}(v)) = \sum_{k=0}^{|V|} O(|E|) = O(|V| \cdot |E|)
```

**这就是 Bellman-Ford 算法！（只是计算顺序略有不同）**

> <span style="color:#1e8449;font-weight:bold;">[note] Note（译者注）:</span> 这一条的核心是一个可复用的证明模板：给带环图补「已用边数」这个坐标，环自动消失，而且正确性能用对 $k$ 的 strong induction（强归纳，即 6.042J 里那套「假设所有更小情形成立」的归纳）严格证出来。模板三步：造坐标让依赖严格递减，用归纳证递推正确，用「势严格递减」证无环。
>
> 第一步，坐标怎么造。定义 $\delta_k(s,v)$ 为从 $s$ 到 $v$、至多走 $k$ 条边的路径的最小权重，$k$ 从 0 到 $|V|$。递推按最短路径的最后一条边分类：
>
> $\delta_k(s,v) = \min\{\delta_{k-1}(s,u) + w(u,v) \mid u \in \text{Adj}^-(v)\} \cup \{\delta_{k-1}(s,v)\}$
>
> 第二项「不改进」不是可选项而是必须项：一条至多 $k-1$ 条边的路径本身也是至多 $k$ 条边的路径，漏掉它会让「$\delta_k$ 随 $k$ 单调不增」这条性质断掉，负环检测随之失效。
>
> 第二步，正确性。要证 $\delta_k(s,v)$ 恰好等于「至多 $k$ 条边」的最短长度。对 $k$ 归纳。基础 $k=0$：零条边只能停在自己，$\delta_0(s,s)=0$ 其余为 $\infty$，成立。归纳步设命题对 $k-1$ 成立。取任意一条至多 $k$ 条边的 $s\to v$ 路径 $Q$：若 $Q$ 不足 $k$ 条边，由归纳假设 $w(Q)\ge\delta_{k-1}(s,v)$，落在第二项；若恰有 $k$ 条边，写 $Q = Q' + (u,v)$，其中 $Q'$ 是至多 $k-1$ 条边的 $s\to u$ 路径，于是 $w(Q) = w(Q') + w(u,v) \ge \delta_{k-1}(s,u) + w(u,v)$，落在第一项。反方向，递推取到的每个候选都由一条真实的、至多 $k$ 条边的路径实现。两侧互夹，等号成立。这个「一侧给下界、一侧给构造、夹出等号」正是证明递推正确性的标准骨架，与 CLRS §24.1 的引理结构一致。
>
> 第三步，无环。给每个子问题 $(k,v)$ 配势 $\phi(k,v)=k$，每条依赖都从 $(k,v)$ 指向 $(k-1,u)$，势严格减一。若存在有向环，绕一圈回到原处势必须不变，与「每步严格减」矛盾。这是 potential argument（势函数论证）：不必把图摊开逐点检查，只要找到一个沿依赖边严格单调的量。同一个论证后面在 Floyd–Warshall 与 Piano 两节会被原样复用。
>
> 手算一遍。取 $V=\{s,a,b\}$，边 $s\to a$ 权 4、$a\to b$ 权 $-2$、$b\to a$ 权 3、$s\to b$ 权 5，此时 $a\to b\to a$ 一圈权 $1$，无负环：
>
> `k=0:  (s,a,b) = (0, ∞, ∞)`
> `k=1:  (s,a,b) = (0, 4, 5)`
> `k=2:  (s,a,b) = (0, 4, 2)`
> `k=3:  (s,a,b) = (0, 4, 2)`
>
> 第 2 轮给出 $\delta_2(s,b)=2$：走 $s\to a\to b$ 权 $4-2=2$，比直连的 5 小。第 3 轮不再变化，说明 $|V|-1=2$ 轮已收敛。现在把 $b\to a$ 的权改成 1，一圈变 $-1$，成了 negative-weight cycle（负权环）：
>
> `k=1:  (0, 4, 5)`
> `k=2:  (0, 4, 2)`
> `k=3:  (0, 3, 2)`
> `k=4:  (0, 3, 1)`
> `k=5:  (0, 2, 1)`
>
> 第 $|V|$ 轮（$|V|=3$，即第 3 轮）仍有改进——$a$ 从 4 掉到 3——判据立刻报负环，对应讲义第 5 步那句「否则某个 $\delta_{|V|}(s,v)<\delta_{|V|-1}(s,v)$」。为什么必须等到第 $|V|$ 轮：无负环时的最短路径一定可以取简单路径，至多 $|V|-1$ 条边，所以第 $|V|-1$ 轮必然收敛；只有负环能让第 $|V|$ 轮继续改进。这条推理同时给出了「$|V|-1$ 轮」这个数字的来源，不必背。
>
> 与 CLRS §24.1 只差一处：书里是 in-place（原地）松弛，每轮直接改同一张表，跑 $|V|-1$ 轮；讲义这里是 out-of-place（另存新表）分层，第 $k$ 轮只读第 $k-1$ 轮。两者结果相同、都是 $O(VE)$，分层版多花 $O(V^2)$ 存储，换来「每轮状态可回溯」和上面更干净的归纳证明。也正因为多了一维状态，它落在 DP 的框架里而不是贪心松弛的框架里。
>
> 一个常用优化顺带说清：若某一轮完全没有更新，就说明已经收敛，可以提前退出。此时实际轮数等于「所有最短路径里最多的边数」$l$，复杂度从 $O(VE)$ 降到 $O(lE)$。分层表天然支持这个判断——只需比较第 $k$ 层与第 $k-1$ 层是否逐项相同，不必额外记账；而原地版本要靠一个布尔标记，因为改在同一张表上看不出「这轮动没动过」。
>
> 顺带把名字说清，免得被术语唬住。dynamic（动态）与 programming（规划）都不是计算机意义上的词：1950 年秋 Bellman 在 RAND 公司要给多阶段决策过程起名，担心当时的国防部长 Wilson 反感 research（研究）一词，就挑了 planning 的替代词 programming。🎥 *Demaine*："Mostly because it sounded cool, and he was trying to impress government agencies giving him grants."（翻译：主要是因为它听起来很酷，他想打动给他拨款的政府机构。） 算法的实质就是上面那一层摊开，与名字无关。

<!-- 并自 LNotes_17（v1 紧凑版）：L43, L45-L46, L50, L59-L60, L64-L66, L71, L78 -->
- 扩张 subproblems 以加入信息，使结构变成 acyclic（无环）！
- $\delta_k(s, v)$ = 从 $s$ 到 $v$、使用至多 $k$ 条 edges 的 shortest path 的 weight。
- 其中 $v \in V$，$0 \le k \le |V|$。
- 猜从 $s$ 到 $v$ 的 shortest path 上的最后一条 edge $(u, v)$。
- $\delta_0(s, s) = 0$；对 $v \ne s$ 有 $\delta_0(s, v) = \infty$（没有 edges）。
- （画出 subproblem graph。）
- 若存在有限的 shortest path，则 $\delta(s, v) = \delta_{|V|-1}(s, v)$。
- 否则某个 $\delta_{|V|}(s, v) < \delta_{|V|-1}(s, v)$，说明 path 含 negative-weight cycle。
- 可以记录 parent pointers，指向使 recurrence 取到最小的那个 subproblem。
- subproblem $\delta_k(s, v)$ 的 work：$O(\deg_{in}(v))$。
- 这不就是 Bellman-Ford 吗！（只是计算顺序略有不同。）

---

## <span style="color:#2471a3;font-weight:bold;">[section]</span> <span style="color:#c0392b">All-Pairs Shortest Paths: Floyd–Warshall（全源最短路径：Floyd–Warshall 算法）</span>

- 可以直接沿用 Bellman-Ford 的方式定义子问题 $\delta_k(u, v)$ = 从 $u$ 到 $v$ 最多用 $k$ 条边的最小权重
- 这样运行时间是 Bellman-Ford 的 $|V|$ 倍，即 $O(|V|^2 \cdot |E|) = O(|V|^4)$
- 从 L14 知道更好的算法：Johnson 算法达到 $O(|V|^2 \log |V| + |V| \cdot |E|) = O(|V|^3)$
- 可以用一个简单的 dynamic program（动态规划）达到 $\Theta(|V|^3)$ 的运行时间（稠密图下与 Johnson 持平），这就是 **Floyd–Warshall** 算法
- 给顶点编号，使 $V = \{1, 2, \ldots, |V|\}$

**1. Subproblems（子问题）**

- $d(u, v, k)$ = 从 $u$ 到 $v$ 的、只使用顶点集合 $\{1, 2, \ldots, k\} \cup \{u, v\}$ 中的顶点的路径的最小权重
- 对所有 $u, v \in V$ 和 $1 \le k \le |V|$

**2. Relate（递推）**

```math
x(u, v, k) = \min\{x(u, k, k-1) + x(k, v, k-1), \ x(u, v, k-1)\}
```

- **只有常数个分支！** 不再需要猜测上一条边/上一个顶点

**3. Topological order（拓扑序）**

- 递增 $k$：递推只依赖更小的 $k$

**4. Base（基础情形）**

- $x(u, u, 0) = 0$
- 若 $(u, v) \in E$，则 $x(u, v, 0) = w(u, v)$
- 若以上都不满足，则 $x(u, v, 0) = \infty$

**5. Original problem（原问题）**

- 对所有 $u, v \in V$，求 $x(u, v, |V|)$

**6. Time（时间）**

- $O(|V|^3)$ 个子问题
- 每个 $O(1)$ 工作量
- 总计 $O(|V|^3)$
- 每个子问题依赖数恒为常数，把运行时间里的 $O(|E|)$ 因子降到了 $O(|V|)$

> <span style="color:#1e8449;font-weight:bold;">[note] Note（译者注）:</span> 这一条补两个缺口：为什么转移「恰好」只剩两个分支，以及把 $D$ 矩阵一步步填出来。前者是最容易背下来却讲不出来的地方。
>
> 先看为什么「至多 $k$ 条边」这条路在全源问题上走不通。单源 Bellman-Ford 是 $O(VE)$，对每个源点各跑一遍得 $O(V^2E)$；稠密图 $E=\Theta(V^2)$ 时是 $O(V^4)$。要压到 $O(V^3)$，必须换一个约束维度：不约束边数，改约束中间顶点。
>
> 定义 $d(u,v,k)$ 为从 $u$ 到 $v$、中间顶点全部取自 $\{1,\ldots,k\}$ 的路径的最小权重，端点 $u,v$ 本身不受限。关键引理：设 $P$ 是 $u\to v$ 的、中间点都在 $\{1..k\}$ 内的最短路径。则 $P$ 要么不经 $k$，此时它的中间点全在 $\{1..k-1\}$，值由 $d(u,v,k-1)$ 给出；要么经过 $k$。若经过两次以上，取第一次到最后一次之间那段 $k\to k$ 的闭合回路，它的中间点都在 $\{1..k-1\}$；无负环时这段权重非负，删掉不增大总权重，于是反复删到只剩一次。只剩一次时 $P$ 被 $k$ 切成 $u\to k$ 与 $k\to v$ 两段，两段中间点都在 $\{1..k-1\}$，分别由 $d(u,k,k-1)$ 与 $d(k,v,k-1)$ 定价。两项足够，且两项都实现得了，故 $\min$ 取等。
>
> 这里有两个最容易写错的点。其一，两段的第三坐标必须是 $k-1$ 而不是 $k$：若写成 $d(u,k,k)$，就允许 $k$ 出现在 $u\to k$ 的中间点上，递推自己引用自己，拓扑序立刻没了。其二，「只取一次」这一步依赖无负环：有负环时删掉回路反而增大权重，最短路根本不存在，引理前提不成立——所以 Floyd–Warshall 的适用前提是无负权环，检测办法是跑完后看某个 $d(i,i)$ 是否小于 0。
>
> 手算一个四顶点图：边 $1\to2$ 权 3、$2\to3$ 权 1、$3\to4$ 权 2、$2\to4$ 权 10、$4\to1$ 权 1。$D^{(0)}$ 就是邻接矩阵：
>
> | $D^{(0)}$ | 1 | 2 | 3 | 4 |
> | --- | --- | --- | --- | --- |
> | 1 | 0 | 3 | ∞ | ∞ |
> | 2 | ∞ | 0 | 1 | 10 |
> | 3 | ∞ | ∞ | 0 | 2 |
> | 4 | 1 | ∞ | ∞ | 0 |
>
> 放行顶点 1：只有 $4\to1$ 进、$1\to2$ 出，唯一改动是 $d(4,2)$ 从 ∞ 降到 $1+3=4$。
>
> | $D^{(1)}$ | 1 | 2 | 3 | 4 |
> | --- | --- | --- | --- | --- |
> | 1 | 0 | 3 | ∞ | ∞ |
> | 2 | ∞ | 0 | 1 | 10 |
> | 3 | ∞ | ∞ | 0 | 2 |
> | 4 | 1 | 4 | ∞ | 0 |
>
> 放行顶点 2：$d(1,3)$ 从 ∞ 降到 $3+1=4$，$d(1,4)$ 从 ∞ 降到 $3+10=13$，$d(4,3)$ 从 ∞ 降到 $4+1=5$。
>
> | $D^{(2)}$ | 1 | 2 | 3 | 4 |
> | --- | --- | --- | --- | --- |
> | 1 | 0 | 3 | 4 | 13 |
> | 2 | ∞ | 0 | 1 | 10 |
> | 3 | ∞ | ∞ | 0 | 2 |
> | 4 | 1 | 4 | 5 | 0 |
>
> 放行顶点 3：$d(1,4)$ 从 13 降到 $4+2=6$，$d(2,4)$ 从 10 降到 $1+2=3$。放行顶点 4：$d(2,1)$ 从 ∞ 降到 $3+1=4$，$d(3,1)$ 从 ∞ 降到 $2+1=3$，$d(3,2)$ 从 ∞ 降到 $3+4=6$。最终
>
> | $D^{(4)}$ | 1 | 2 | 3 | 4 |
> | --- | --- | --- | --- | --- |
> | 1 | 0 | 3 | 4 | 6 |
> | 2 | 4 | 0 | 1 | 3 |
> | 3 | 3 | 6 | 0 | 2 |
> | 4 | 1 | 4 | 5 | 0 |
>
> 注意 $d(1,4)$ 的演化是 ∞ → 13 → 6，跨度三步：第一次能到达，第二次换更便宜的中转，第三次再换。每步只做一次加法与一次取小，这正是「常数分支」的实感。子问题总数是 $|V|^2(|V|+1)=4\times4\times5=80$，每个两次比较，与 $|V|^3$ 同阶。
>
> 跨课程连接落在 Strang 线性代数的矩阵乘法上：$c_{ij}=\sum_k a_{ik}b_{kj}$ 用的是同一套 $i$、$k$、$j$ 三层循环，$k$ 在中间。区别有两处。第一，矩阵乘法里 $k$ 是求和下标，三层循环的次序可以随意调换（加法与乘法都满足结合律），而这里 $k$ 是「放行」的次序，必须在最外层——因为 $d(u,v,k)$ 的定义本身就编码了 $k$ 的次序，这正是换了算术之后失去的性质。第二，矩阵乘法把每条走法都累加进和里，最短路径只保留最好的一条，所以取 $\min$ 而不是 $\sum$。同一个循环骨架，把「加、乘」换成「取小、加」，就得到另一个算法；CLRS §25.1 的 shortest paths and matrix multiplication（最短路径与矩阵乘法）讲的就是这条路的中间站。
>
> 还有一个实现细节值得记：书里的 Floyd–Warshall 是 in-place（原地）的，只开一张 $|V|\times|V|$ 的表，第 $k$ 轮直接改它自己。它为什么不会读到被本轮污染的值？因为本轮改动 $d(u,k)$ 的候选是 $d(u,k)+d(k,k)$，而无负环时恒有 $d(k,k)=0$，取小之后原值不变；$d(k,v)$ 同理。换句话说「第 $k$ 行与第 $k$ 列在一整轮内是常量」，两层内层循环才能安全地原地覆盖。若把 $k$ 挪到最内层，这条性质立刻失效，读到的 $d(u,k)$ 已经是本轮改过的值。
>
> 与 Johnson 算法的分工也顺带说清：Johnson 先跑一遍 Bellman-Ford 重赋权、再跑 $|V|$ 遍 Dijkstra，稀疏图更快；Floyd–Warshall 不在乎负权边、只在稠密图 $E=\Theta(V^2)$ 时才与 Johnson 同阶，但它的三重循环几乎无分支，常数极小。选哪个只看 $E$ 与 $V^2$ 的比。

<!-- 并自 LNotes_17（v1 紧凑版）：L82-L86, L90-L91, L96, L110, L117 -->
- 可以像 Bellman–Ford 那样定义 subproblems：$\delta_k(u, v)$ = 从 $u$ 到 $v$、使用至多 $k$ 条 edges 的 path 的最小 weight。
- 得到的运行时间是 $|V|$ 次 Bellman–Ford，即 $O(|V|^2 \cdot |E|) = O(|V|^4)$。
- 从 L14 已知更好的 algorithm：Johnson 达到 $O(|V|^2 \log |V| + |V| \cdot |E|) = O(|V|^3)$。
- 用一个简单的 dynamic program —— 称为 Floyd–Warshall —— 也能达到 $\Theta(|V|^3)$ 运行时间（对 dense graphs 与 Johnson 相当）。
- 给 vertices 编号，使 $V = \{1, 2, \dots, |V|\}$。
- $d(u, v, k)$ = 从 $u$ 到 $v$、只使用 $\{1, 2, \dots, k\} \cup \{u, v\}$ 中 vertices 的 path 的最小 weight。
- 其中 $u, v \in V$，$1 \le k \le |V|$。
- 只有 constant branching（常数分支）！不再需要猜前一个 vertex / edge。
- 对所有 $u, v \in V$ 取 $x(u, v, |V|)$。
- 每个 subproblem 只有常数个 dependencies，这把 running time 中的 $O(|E|)$ 因子降到了 $O(|V|)$。

---

## <span style="color:#2471a3;font-weight:bold;">[section]</span> <span style="color:#c0392b">Arithmetic Parenthesization（算术表达式括号化）</span>

- Input（输入）：算术表达式 $a_0 \ *_1 \ a_1 \ *_2 \ a_2 \ \cdots \ *_{n-1} \ a_{n-1}$，其中每个 $a_i$ 是整数，每个 $*_i \in \{+, \times\}$
- Output（输出）：在何处加括号使表达式求值结果最大
- Example（例子）：$7 + 4 \times 3 + 5 \to ((7) + (4)) \times ((3) + (5)) = 88$
- **允许负整数！**
- Example（例子）：$7 + (-4) \times 3 + (-5) \to ((7) + ((-4) \times ((3) + (-5)))) = 15$

**1. Subproblems（子问题）**

- 只对每个子数组求最大值够吗？**不够！** $(-3) \times (-3) = 9 > (-2) \times (-2) = 4$
- $x(i, j, \text{opt})$ = 对 $a_i *_{i+1} \cdots *_{j-1} a_{j-1}$ 加括号所能得到的 opt（最优）值
- 对所有 $0 \le i < j \le n$ 和 $\text{opt} \in \{\min, \max\}$

**2. Relate（递推）**

- 猜测最外层括号的位置 / 最后一步被计算的运算
- $x(i, j, \text{opt}) = \text{opt}\{x(i, k, \text{opt}') \ *_k \ x(k, j, \text{opt}'') \mid i < k < j;\ \text{opt}', \text{opt}'' \in \{\min, \max\}\}$

**3. Topological order（拓扑序）**

- 递增 $j - i$：子问题 $x(i, j, \text{opt})$ 只依赖 $j - i$ 严格更小的子问题

**4. Base（基础情形）**

- $x(i, i+1, \text{opt}) = a_i$：只有一个数，没有运算了！

**5. Original problem（原问题）**

- $X(0, n, \max)$（讲义此处大写 $X$ 与递推的小写 $x$ 是同一子问题的记号混用，同 Floyd–Warshall 一节的 $d/x$，见下注）
- 存储 parent pointers（父指针）**两个**，以找出括号化方案（它构成一棵 binary tree（二叉树）！）

**6. Time（时间）**

- 子问题数量：少于 $n \cdot n \cdot 2 = O(n^2)$
- 每个子问题工作量 $O(n) \cdot 2 \cdot 2 = O(n)$
- 运行时间 $O(n^3)$

> <span style="color:#1e8449;font-weight:bold;">[note] Note（译者注）:</span> 这一条补两件事：为什么 min 必须一并维护的第一性原理，以及一个「只存 max 就会算错」的可手算反例——反例里能精确定位错在哪一步。
>
> 先把问题写成集合语言。设 $S_{ij}$ 是子串 $a_i *_i \cdots *_{j-1} a_{j-1}$ 全部括号化所得取值的集合，转移是 $S_{ij} = \bigcup_{i<k<j}\{x *_k y \mid x \in S_{ik},\ y \in S_{kj}\}$。子问题要的不是整个集合，只是 $\min S_{ij}$ 与 $\max S_{ij}$ 两个数，因为外层除了极值什么都不用。
>
> 角点引理：固定 $k$ 与 $y$，映射 $x \mapsto x *_k y$ 是 $x$ 的一次函数——$*_k$ 是加时斜率为 1，是乘时斜率为 $y$。一次函数在区间上取极值必在端点，所以 $x$ 只需取 $\min S_{ik}$ 或 $\max S_{ik}$；再对 $y$ 重复一次，极值必落在四个组合里。四选一不是启发式，是穷尽：这是「bilinear（双线性）结构把极值逼到角点」的直接推论。
>
> 于是问题收窄为：四个角点里，$\min$ 那一侧什么时候会赢。若 $y<0$，映射 $x\mapsto xy$ 严格递减，$x$ 取 $\min$ 反而给出 $y$ 方向上的最大；若 $*_k$ 是加，$x\mapsto x+y$ 恒递增，永远只有 $\max$ 那一侧赢。后一种情形正是 CLRS §15.5 的 optimal binary search tree（最优二叉搜索树）只需单值的原因：那里权重是非负概率、算子是加法，单调性从头到尾没被破坏。
>
> 反例。表达式 $(-2)\times 2 + 2\times (-2)$，两个算子依次是 $\times,+,\times$，五种括号化逐个算：$((-2)\times2)+(2\times(-2))=-8$；$(((-2)\times2)+2)\times(-2)=4$；$(-2)\times(2+(2\times(-2)))=4$；$((-2)\times(2+2))\times(-2)=16$；$(-2)\times((2+2)\times(-2))=16$。最大值 16。
>
> 只用 max 走一遍 DP。区间 $[0,2)$ 得 $-4$，$[1,3)$ 得 $4$，$[2,4)$ 得 $-4$；$[0,3)$ 得 $\max(-4+2,\,-4\times2)=-2$；$[1,4)$ 得 $\max(2+(-4),\,4\times(-2))=-2$。根处按算子分类：$k=1$ 用 $\times$ 得 $(-2)\times(-2)=4$，$k=2$ 用 $+$ 得 $-4+(-4)=-8$，$k=3$ 用 $\times$ 得 $(-2)\times(-2)=4$。答案 $4$，错，真值 16。
>
> 错的正是 $k=1$ 那一步：它需要区间 $[1,4)$ 的**最小值**。区间 $[1,4)$ 是 $2+2\times(-2)$，两种括号化给 $-2$ 与 $(2+2)\times(-2)=-8$；只存 max 时手里只有 $-2$，乘 $-2$ 得 $4$；若手里有 $-8$，乘 $-2$ 得 $16$。负得越狠，乘上负数之后反而越大——这就是必须带上 min 的全部原因，一句话说完：外层是负数的时候，内层的坏消息是好消息。
>
> 补上 min 之后：$[1,4)$ 存 $(-8,-2)$，$[0,3)$ 存 $(-8,-2)$，根处 $k=1$ 取 $(-2)\times(-8)=16$，$k=3$ 取 $(-8)\times(-2)=16$，$k=2$ 取 $-4+(-4)=-8$，汇总得 16，与穷举一致。
>
> 跨课程连接：100B 的 real analysis（实分析，教材用 TBB）里不等号的两条性质——$a\le b$ 且 $c>0$ 时 $ac\le bc$；$a\le b$ 且 $c<0$ 时 $ac\ge bc$。第二条就是上面「负得越狠越大」的一般形式，本题只在整数上用到它，但成立的理由与实数上是同一套序性质，不是「负负得正」这条口诀能替代的。它不是必须懂的额外知识，只是把直觉写成了可引用的形式。
>
> 一个边界澄清：双值够不够，取决于算子对每个变量是否线性，而不取决于算子有多少个。若允许减法，$x-y$ 对 $x$ 与对 $y$ 各自都是一次函数，极值仍落在四个角点上，双值依旧穷尽；真正会破坏这套结构的是非线性算子——例如先取绝对值再相乘、或者平方——那时角点论证失效，必须另想办法。本题只用加法与乘法，所以「四选一」是恰好够用而不是碰巧够用。
>
> 另一个工程后果：父指针要存两份。目标只取 max，但最优路径完全可能在某一层走 min 分支（上面 $k=1$ 那一步就是），所以 $\min$ 与 $\max$ 各留一个切分点下标；回溯时从根按 max 方向走，到每一层再按实际用到的是哪一侧跳。少存一份，就只能还原出目标值而还原不出括号方案——这正是讲义第 5 步强调「存储两个 parent pointers」的原因，它构成一棵 binary tree（二叉树），每个内部结点对应一个最外层切分点。
>
> 还要划清一个界线，免得把双值当成区间 DP 的标配。CLRS §15.2 的 matrix-chain multiplication（矩阵链乘法）骨架与这里完全同构——区间子问题、猜最后一个切分点、$O(n^3)$——但它的代价是标量乘法次数，非负、按加法累加，单调，所以只需一个值。可见双值不是「区间 DP 的要求」，而是「运算不保序」的要求：先看算子在负数上会不会翻转顺序，翻转才付这两倍价钱。

<!-- 并自 LNotes_17（v1 紧凑版）：L121-L122, L124, L129-L131, L135-L136, L140, L144, L149, L153-L154 -->
- Input：arithmetic expression（算术表达式）$a_0 \ast_1 a_1 \ast_2 a_2 \cdots \ast_{n-1} a_{n-1}$，其中每个 $a_i$ 是 integer，每个 $\ast_i \in \{+, \times\}$。
- Output：括号加在哪里，才能使表达式的求值最大。
- 允许 negative integers（负整数）！
- 只需对每个 subarray 取最大就够了吗？不够！$(-3) \times (-3) = 9 > (-2) \times (-2) = 4$。
- $x(i, j, \text{opt})$ = 对 $a_i \ast_{i+1} \cdots \ast_{j-1} a_{j-1}$ 加括号所能得到的 opt 值。
- 其中 $0 \le i < j \le n$，$\text{opt} \in \{\min, \max\}$。
- 猜最外层括号的位置 / 最后求值的那个 operation。
- $x(i, j, \text{opt}) = \text{opt}\bigl\{x(i, k, \text{opt}') \ast_k x(k, j, \text{opt}'') \mid i < k < j;\ \text{opt}', \text{opt}'' \in \{\min, \max\}\bigr\}$。
- 按 $j - i$ 递增：subproblem $x(i, j, \text{opt})$ 只依赖 $j - i$ 严格更小的 subproblems。
- $x(i, i + 1, \text{opt}) = a_i$：只剩一个数，没有 operations 可做了！
- 存 parent pointers（两个！）以找出 parenthesization（它构成一棵 binary tree！）。
- subproblems 个数：少于 $n \cdot n \cdot 2 = O(n^2)$。
- 每个 subproblem 的 work：$O(n) \cdot 2 \cdot 2 = O(n)$。

---

## <span style="color:#2471a3;font-weight:bold;">[section]</span> <span style="color:#c0392b">Piano Fingering（钢琴指法）</span>

- 给定 $t_0, t_1, \ldots, t_{n-1}$ 共 $n$ 个要依次用右手弹奏的单音（以后会推广到多音、双手）
- 演奏者右手有手指 $1, 2, \ldots, F$（对多数人 $F = 5$）
- 给定难度度量 $d(t, f, t', f')$：从「音符 $t$ 用指法 $f$」过渡到「音符 $t'$ 用指法 $f'$」的难度
  - 通常是对各种困难项的罚分之和，例如：
  - $1 < f < f'$ 且 $t > t'$：不舒服（下一手指编号更大、手向高音侧移动，却要弹更低的音——手指走向与音高走向相反，需交叉手腕）
  - Legato（连奏，平滑弹奏）要求 $t \ne t'$（否则罚分为无穷）
  - Weak-finger rule（弱指规则）：尽量避免 $f' \in \{4, 5\}$（无名指、小指弱）
  - $\{f, f'\} = \{3, 4\}$：烦人（中指与无名指之间的过渡）
- Goal（目标）：给每个音符分配指法，使总难度最小

**First attempt（第一次尝试）：**

1. Subproblems（子问题）
   - $x(i)$ = 弹奏音符 $t_i, t_{i+1}, \ldots, t_{n-1}$ 的最小总难度
2. Relate（递推）
   - 猜测第一个手指：给 $t_i$ 分配指法 $f$
   - $x(i) = \min\{x(i+1) + d(t_i, f, t_{i+1}, ?) \mid 1 \le f \le F\}$
   - **信息不足，填不了 $?$**：需要知道 $x(i+1)$ 开头用的是哪个手指
   - 不同的起始手指对 $x(i+1)$ 和 $d(t_i, f, t_{i+1}, ?)$ 的影响可能好坏参半
   - 需要一张表，把「起始手指」映射到 $x(i+1)$ 的最优解
   - 即：需要用 start condition（起始条件）扩展子问题

> <span style="color:#7f8c8d;">「信息不足 → 扩展子问题」正是 L16 结尾口诀的现场演绎（节选）：If you lack the natural subproblem to recurse on, try subproblem constraint/expansion!（若缺少可递归的自然子问题，试试子问题约束/扩展！）</span>

**Solution（解法）：**

1. Subproblems（子问题）
   - $x(i, f)$ = 从「音符 $t_i$ 用指法 $f$」开始，弹奏音符 $t_i, t_{i+1}, \ldots, t_{n-1}$ 的最小总难度
   - 对所有 $0 \le i < n$ 和 $1 \le f \le F$
2. Relate（递推）
   - 猜测下一个手指：给 $t_{i+1}$ 分配指法 $f'$
   - $x(i, f) = \min\{x(i+1, f') + d(t_i, f, t_{i+1}, f') \mid 1 \le f' \le F\}$
3. Topological order（拓扑序）
   - 递减 $i$（$f$ 任意顺序）
4. Base（基础情形）
   - $x(n-1, f) = 0$（没有后续过渡）
5. Original problem（原问题）
   - $\min\{x(0, f) \mid 1 \le f \le F\}$
6. Time（时间）
   - $\Theta(n \cdot F)$ 个子问题
   - 每个子问题 $\Theta(F)$ 工作量
   - 总计 $\Theta(n \cdot F^2)$
   - **与音符种类数无关！**

> <span style="color:#1e8449;font-weight:bold;">[note] Note（译者注）:</span> 这一条把「为什么必须补一个坐标」推到根上：不是「感觉信息不够」，而是取 min 这一步本身不可逆。顺带把 $F=2$、三个音的小表完整算出来，让「坍缩」这件事可以被指认到具体数字。
>
> 把 DP 看成一组表项。每个表项是一个函数，转移要求前一层的表项足以唯一确定后一层的计算。第一次尝试里 $x(i)$ 是 $\min_{f} x(i,f)$ 的结果，而 min 是一个多对一的压缩：$F$ 个不同的值被压成一个数，且不留下「是哪个 $f$ 取的」。压缩之后不可逆——看到 $x(i)=1$ 复原不出取到 1 的是哪根手指。而过渡难度 $d(t_{i-1},f,t_i,f')$ 恰恰依赖那个被丢掉的 $f'$。信息断在这里，不是「想得更细」能补的。
>
> 修法的形式很干净：不做压缩，保留 $F$ 个平行表项 $x(i,f)$。这样转移里只剩一个未知量 $f'$，枚举 $F$ 种即可；若同时保留两个未知量就会退化成 $F^2$ 分支，这也解释了为什么递推是「猜下一个手指」而不是「猜当前与下一个」。坐标一旦钉进子问题，转移里的自由变量就少一个。
>
> 具体算。三个音 $t_0=60$、$t_1=63$、$t_2=60$（MIDI 音高），右手 $F=2$（拇指、食指）。过渡难度取 $d(t,f,t',f') = |f-f'| + c(t,t') + [f'=2]$，其中 $c$ 只依赖音高差，此处两处都是 1；$[f'=2]$ 是弱指罚分，用食指多付 1。基础 $x(2,1)=x(2,2)=0$。
>
> $x(1,1)=\min(0+0+1+0,\ 0+1+1+1)=1$，两条候选分别是 $f'=1$ 与 $f'=2$。$x(1,2)=\min(0+1+1+0,\ 0+0+1+1)=2$，两条候选并列。
>
> $x(0,1)=\min(x(1,1)+0+1+0,\ x(1,2)+1+1+1)=\min(2,5)=2$。$x(0,2)=\min(x(1,1)+1+1+0,\ x(1,2)+0+1+1)=\min(3,4)=3$。原问题取 $\min(2,3)=2$。
>
> 把第 1 层写成列向量更清楚：$x(1,\cdot)=\begin{pmatrix} 1 \\ 2 \end{pmatrix}$，两个分量依次对应 $f=1$ 与 $f=2$。若只许存一个数，这个向量就被压成它的最小值 1，第二个分量连同「它属于 $f=2$」这条信息一起消失。
>
> 现在的关键观察：把第 1 层压成单值，得 $\bar{x}(1)=\min(1,2)=1$，但 $x(1,1)=1$ 与 $x(1,2)=2$ 相差 1。若下游某个 $f$ 只允许接 $f'=2$（例如 $f'=1$ 因别的规则被排除），真实代价是 2，而坍缩表报出的 1 会把它低估成 1——误差正好等于被压掉的那 1。表里那两个数 $1$ 与 $2$ 不是一个数的两种写法，而是两条不同的路径，压掉就没了。
>
> 这里有一处代价值得量化。若偷懒把当前手指与下一手指都留在转移里当自由变量，每个状态的分支就是 $F^2$ 而不是 $F$，总时间从 $\Theta(nF^2)$ 涨到 $\Theta(nF^3)$，白白多乘一个 $F$。把当前手指钉进坐标、只猜下一个，等于用「多存 $F$ 倍表项」换掉「每步多乘 $F$ 倍分支」；在有记忆化的表里这笔交换永远划算——存储涨 $F$ 倍、时间降 $F$ 倍，而且存下来的值还能被不同的上层表项复用。
>
> 但补坐标的必要性不该被当成通则。若过渡难度不依赖 $f'$（例如所有手指同样灵巧、罚分只与音高差有关），坍缩就没有损失，$x(i)$ 完全够用；反过来，只要 $d$ 对 $f'$ 有任意一处敏感，坍缩就会在某个输入上给出错值。判断方法很朴素：把转移要读的下标逐个列出来，每一个都必须出现在子问题的参数里，缺一个就补一个。
>
> 与 6.042J 的加强归纳假设是同一件事的两个侧面。证明里 $P(n)$ 证不动，通常是因为 $P(n)$ 说得太少；补一条不变量成 $Q(n)$，反而证得下去。这里 $x(i)$ 说得太少，补一个坐标成 $x(i,f)$ 反而算得下去。区别在于代价有名字：归纳里加强假设不用付任何东西，DP 里每补一个坐标就让子问题数乘以该坐标的取值范围，所以补之前要先看这个范围大不大。
>
> 与 L16 的 LIS 第一次失败对照着看也成立：那里 $x(i)$ 只存「以 $i$ 结尾的最优长度」，转移却要比较 $a_j<a_i$ 的所有 $j$，缺的是「上一个下标」这个状态；结构上同样是「被 min 或 max 压掉的信息正是转移需要的」。所以这条模板可以记成一句话：**转移里出现问号，就把问号对应的量变成下标**。最后原问题 $\min_f x(0,f)$ 把 $f$ 解绑，正对应「递推设约束、原问题解约束」这条分工。

<!-- 并自 LNotes_17（v1 紧凑版）：L159, L161-L164, L173, L178, L181-L182, L189-L190, L195, L207, L214 -->
- 给定 $n$ 个单音组成的序列 $t_0, t_1, \dots, t_{n-1}$，用右手弹奏（之后会推广到多个音与双手）。
- 给定难度度量 $d(t, f, t', f')$：从「用 finger $f$ 弹 note $t$」转到「用 finger $f'$ 弹 note $t'$」的难度。
  - 通常是各种难度的 penalty（惩罚）之和，例如：
  - $1 < f < f'$ 且 $t > t'$ 是不舒服的。
  - Legato（连奏、平滑）要求 $t \ne t'$（否则 penalty 无限大）。
- $x(i)$ = 弹奏 notes $t_i, t_{i+1}, \dots, t_{n-1}$ 的最小总难度。
- $x(i) = \min\{x(i + 1) + d(t_i, f, t_{i+1}, \text{?}) \mid 1 \le f \le F\}$。
- 但不同的起手 finger 会同时影响 $x(i + 1)$ 与 $d(t_i, f, t_{i+1}, \text{?})$，可能一好一坏。
- 需要一张表，把起手 fingers 映射到 $x(i + 1)$ 的 optimal solutions。
- $x(i, f)$ = 在 note $t_i$ 上以 finger $f$ 起手、弹奏 notes $t_i, t_{i+1}, \dots, t_{n-1}$ 的最小总难度。
- 其中 $0 \le i < n$，$1 \le f \le F$。
- $x(i, f) = \min\{x(i + 1, f') + d(t_i, f, t_{i+1}, f') \mid 1 \le f' \le F\}$。
- $\min\{x(0, f) \mid 1 \le f \le F\}$。
- 与不同 notes 的个数无关！

---

## <span style="color:#2471a3;font-weight:bold;">[section]</span> <span style="color:#c0392b">Guitar Fingering（吉他指法）</span>

- 同一个音符最多有 $S$ 种弹法（$S$ 为琴弦数）
- 把「finger（手指）」重新定义为 tuple（元组）「(弹该音符的手指, 弹该音符的弦)」
- 整个算法中，$F$ 被替换为 $F \cdot S$
- 运行时间因此为 $\Theta(n \cdot F^2 \cdot S^2)$

<!-- 并自 LNotes_17（v1 紧凑版）：L218-L219 -->
- 同一个 note 最多有 $S$ 种弹法（$S$ = strings 的数量）。
- 把 “finger” 重定义为 tuple（弹该 note 的 finger，弹该 note 的 string）。

## <span style="color:#2471a3;font-weight:bold;">[section]</span> <span style="color:#c0392b">Multiple Notes at Once（同时多个音符）</span>

- 现在假设 $t_i$ 是时刻 $i$ 要同时弹奏的一组音符
- 给定更大的过渡难度函数 $d(t, f, t', f')$
- Goal（目标）：找一个指法指派 $f_i : t_i \to \{1, 2, \ldots, F\}$（指定每个音符用哪个手指，吉他还包括哪根弦），使得

```math
\sum_{i=1}^{n-1} d(t_{i-1}, f_{i-1}, t_i, f_i)
```

最小

- 每个指法 $f_i$ 至多有 $T^F$ 种选择，其中 $T = \max_i |t_i|$
  - 对普通钢琴 $T \le F = 10$（但存在例外）
  - 对吉他 $T \le S$
- $\Theta(n \cdot T^F)$ 个子问题
- 每个子问题 $\Theta(T^F)$ 工作量
- 总计 $\Theta(n \cdot T^{2F})$ 时间
- 当 $T, F \le 10$ 时为 $\Theta(n)$ 时间

> <span style="color:#1e8449;font-weight:bold;">[note] Note（译者注）:</span> 这一条补两层：元组扩展为什么是免费的，以及「同时多音符」为什么撞墙——把状态数、每个状态的分支数、总时间串成一条乘法，看它在哪一步从多项式翻成指数。
>
> 先看元组扩展为什么不花额外代价。吉他上「用哪根手指」不再是单个数，而是（手指，弦）这一对，取值范围是 $F\times S$。$d$ 的定义域跟着变成元组对，转移里「猜下一个」的枚举也跟着枚举元组对；闭包性质一点没动，只是把字母 $F$ 整体替换成 $F\cdot S$。于是 $\Theta(nF^2)$ 变成 $\Theta(nF^2S^2)$——所有地方同步替换，没有一处需要特殊处理。这与 L16 的 LCS 是同一招：那里把两个串的前缀空间取积得 $\Theta(nm)$，这里把同一状态的多个属性取积得 $\Theta(FS)$。区别只在被乘的对象——前者是两个独立输入，后者是同一个实体的复合属性。
>
> 再看「同时多音符」为什么撞墙。时刻 $i$ 有 $T$ 个音要同时按下，每个音独立地从 $F$ 个手指里挑一个，乘法原理给 $F$ 自乘 $T$ 次，即 $F^T$ 种指派。状态数是 $nF^T$，每个状态要枚举 $F^T$ 个后继，总时间 $\Theta(nF^{2T})$。
>
> 讲义这里印的是 $T^F$。按「每指至多一键」恒有 $T\le F$，最坏情形取 $T=F$ 时 $T^F$ 与 $F^T$ 数值相等，结论不变；但 $T<F$ 时两者不同，例如 $T=2$、$F=10$ 时 $F^T=100$ 而 $T^F=1024$，差十倍。读的时候一律按 $F^T$ 理解：底数是手指数 $F$，指数是同时音符数 $T$。
>
> 把量级算出来，取 $n=1000$ 个时刻：
>
> | $F$ | $T$ | 状态数 $F^T$ | 每步分支 $F^{2T}$ | 总时间 | 场景 |
> | --- | --- | --- | --- | --- | --- |
> | 2 | 2 | 4 | 16 | $1.6\times10^{4}$ | DDR 跳舞机 |
> | 5 | 1 | 5 | 25 | $2.5\times10^{4}$ | 钢琴单手单音 |
> | 10 | 2 | 100 | $10^{4}$ | $10^{7}$ | 双手至多两个音 |
> | 10 | 3 | 1000 | $10^{6}$ | $10^{9}$ | 双手至多三个音 |
> | 10 | 10 | $10^{10}$ | $10^{20}$ | $10^{23}$ | 双手十指全用 |
>
> 读表的方式是折算成秒。一次内层迭代做一次取小和一次数组寻址，C 里按每秒 $10^{9}$ 次粗估，$10^{9}$ 次约 1 秒；Python 按每秒 $10^{7}$ 次粗估，$10^{9}$ 次要 100 秒以上。$F=10,T=2$ 掉到 $10^{7}$，同一段代码立刻可用；DDR 的 $F=2,T=2$ 只有 $1.6\times10^{4}$，微秒级。参数差一点点、量级差五个数量级，这就是「指数维必须钉成常数」的实感。
>
> 用 CLRS §15.3 的子问题图口径看最清楚：节点是状态、边是转移，总时间正比于边数，即节点数乘每个节点的出边数，也就是 $nF^T \cdot F^T$。存储只留一层状态，是 $\Theta(F^T)$，可以用滚动数组复用。于是时间与空间被 $T$ 的指数张开成两个不同的量——$T=10$ 时状态数 $10^{10}$ 已经放不进内存，时间更无从谈起。
>
> 则这条心法可以记成一句话：每扩一维，先问它是多项式维还是指数维。多项式维放心扩（$F$、$S$、$|V|$、常数 2），指数维必须先钉成常数再谈可行性。Guitar 的元组扩展落在第一类，同时多音符落在第二类，两者的模板一模一样，差别只在被乘的那个范围是常数还是变量。
>
> 同一模板还被讲义推了一步：DDR 的持续音符（一个箭头要按住若干拍）要求把「每只脚当前的位置」当作后缀子问题的附加状态。位置只有「在某个箭头上」与「在中间」两类，取值范围仍是常数，所以状态数再乘一个常数，总时间仍是 $\Theta(n)$ 量级。这与元组扩展同构：缺什么状态就补什么坐标，只要补的那个范围是常数，代价就只是常数倍。反过来，若某个坐标的取值范围随 $n$ 增长（例如「记住了前 $k$ 个音」而 $k$ 可以任意大），它立刻变成指数维，跨过那条分界线。
>
> 最后把名字的来历收在这里，作为对「为什么叫动态规划」的一次清算。1950 年秋 Bellman 在 RAND 公司要给多阶段决策方法起名，担心当时的国防部长 Wilson 反感 research（研究）一词，于是挑了 planning 的替代词 programming；dynamic（动态）取自方法本身随时间推进的形态。名字是为争取经费挑的，机制是上面这张乘法表。

<!-- 并自 LNotes_17（v1 紧凑版）：L226-L227 -->
- 给定更大的 transition difficulty function $d(t, f, t', f')$。
- Goal：给出指法 $f_i : t_i \to \{1, 2, \dots, F\}$，说明每个 note 怎么按（对吉他还要说明用哪根 string），使 $\sum_{i=1}^{n-1} d(t_{i-1}, f_{i-1}, t_i, f_i)$ 最小。

## <span style="color:#2471a3;font-weight:bold;">[section]</span> <span style="color:#c0392b">Video Game Applications（电子游戏应用）</span>

- **Guitar Hero / Rock Band（吉他英雄 / 摇滚乐队）**
  - $F = 4$（通常只用 4 根手指，对应 5 种不同音符/按键）
- **Dance Dance Revolution（劲舞革命，跳舞机）**
  - $F = 2$（两只脚）
  - $T = 2$（同时至多两个音符）
  - Exercise（练习）：处理持续音符——把「每只脚的位置」（在箭头上还是中间）作为后缀子问题的附加状态

<!-- 并自 LNotes_17（v1 紧凑版）：L240, L243 -->
- Dance Dance Revolution：
  - Exercise：处理 sustained notes（持续音），把「每只脚在哪里」（在某个箭头上，或在中间）作为额外状态加入 suffix subproblems。

---

> <span style="color:#7f8c8d;">MIT OpenCourseWare — 6.006 Introduction to Algorithms, Spring 2020. Lecture 17 讲义翻译版。原文：https://ocw.mit.edu（Terms of Use 见 https://ocw.mit.edu/terms）</span>
