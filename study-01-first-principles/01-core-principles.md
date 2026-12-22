# 第一性原理完整讲义（Section 01–17）

整理自 `@BookNoteApp` 8 页图解指南 *How to Use First Principles Thinking to Solve Any Problem*。

> **导语核心**：大多数人通过“复制别人”来解决问题，在日常小事上这既快又省力。但当问题变得**困难、全新或卡住**时，复制答案会连带复制背后所有的假设（包括错误的假设）。第一性原理的习惯是：**把问题拆解到你确定为真的少数事实上，再从那里重新搭建答案。**

---

## 01｜Copying vs. Reasoning（复制 vs. 推理）

到达一个决定有两种路径：
1. **类比推理 / 复制（Reasoning by analogy / Copying）**：别人这么做似乎管用，我也照着做。
2. **第一性原理推理（Reasoning from first principles）**：从自己处境里的真实事实出发，独立推导出答案。

```text
           Copying (dashed)
Problem ---------------------> Answer
   \                           ^
    \   Reasoning (solid)     /
     +-----> [ Facts ] ------+
```

- **案例（会计师家庭）**：一家人的父母和哥哥都是会计，弟弟选专业时也跟着选会计。这感觉很安全，因为“对家里管用”。但没人核查过它是否适合弟弟、他擅长什么、喜欢什么。**复制隐藏了原本的理由，让你在理由已不再适用时也浑然不觉。**
- **RULE**: *When you notice you are doing something because others do it, stop and check whether their reasons are also true for you.*
  - 中文：当你发现自己做某件事只是因为别人都这么做时，停下来检查他们的理由对你是否也成立。

---

## 02｜What a First Principle Is（什么是第一性原理）

第一性原理是一个**无法再继续拆解的事实**。它不依赖任何人的观点，也不依赖“大家平时怎么干”。两千多年前，亚里士多德将其描述为“认识某件事物最初的根基”。

```text
        [   Beliefs   ]        <- 上层信念（都可以被质疑、被改变）
      [ Beliefs | Beliefs ]
    [ Beliefs | Beliefs | ... ]
  [==== First principles ====] <- 底层基石（无法再质疑的基本事实）
```

你的每一个信念都建立在更底层的信念之上。不断追问“它建立在什么之上”，最终会抵达无法再拆解的真实事实——那就是你的第一性原理。**它上面的所有东西都是可变的，即使已经沿用了很久。**

- **RULE**: *Treat everything you believe about a problem as open to question, except the facts at the very bottom.*
  - 中文：除了最底层的事实之外，把你关于这个问题的一切信念都视为可以质疑的。

---

## 03｜Facts vs. Assumptions（事实 vs. 假设）

人们自以为“知道”的大部分东西其实不是事实，而是**假设（assumption）**：未经核查就信以为真的东西。**从内部看，假设的感觉和事实一模一样**，这正是它极难被发现的原因。

| Facts（事实） | Assumptions（假设） |
| :--- | :--- |
| 12 岁那年考砸过一次数学，老师叹了口气 | “我天生数学不好” |
| 此后从未再系统检验过这一点 | “我选不了理工科、也投不了相关工作” |

- **案例（觉得自己数学不好）**：回溯这个信念的来源，往往只是一次童年考试失败和老师的一声叹息。事实只有“一次考试考砸了”，“数学不好”是叠在上面的假设，却悄悄决定了之后多年的专业与职业选择。
- **RULE**: *Write down everything you believe about the problem. Next to each belief, write "fact" or "assumption". Only count something as a fact if you have checked it yourself.*
  - 中文：把你对这个问题的全部信念写下来，每条旁边标上“事实”或“假设”。**只有你亲自核查过的，才算事实。**

---

## 04｜Ask Why Until You Hit the Bottom（一直问“为什么”直到触底）

挖到问题底层的最快办法是不断追问“为什么”。丰田（Toyota）在工厂里将其标准化，称为 **Five Whys（5 个为什么）**，因为大约追问 5 轮就足够触及真正原因。

```text
Late for work
   -- why? --> Leaves the house late (晚出门 10 分钟)
   -- why? --> Looks for the keys, wallet & badge (找钥匙、钱包、工牌)
   -- why? --> Put down in a different place every evening
   -- root --> [ Keys have no fixed place ]  (门口放一个托盘就能解决)
```

- **案例（上班总迟到）**：真正原因不是“起晚了”，也不是“这人没条理”，而是“钥匙没有固定位置”。一个放在门边的碗就能根治。
- **RULE**: *When a problem keeps happening, ask why it happened, then ask why about your answer. Stop when you reach something you can change directly.*
  - 中文：当一个问题反复出现时，问它为什么发生，再对你的答案继续问为什么。当你追问到一个**你能直接改变的具体原因**时就停下来。

---

## 05｜Break It Into Parts（把它拆成零件）

一个大问题作为整体很难思考；拆成组成部分后，它通常会变成几个更小的问题，其中一些比整体看起来容易得多。

- **案例（SpaceX 火箭原材料成本）**：2000 年代初，马斯克想送火箭去火星，发现买一枚火箭要花几千万美元。他没有接受这个报价，而是问：**火箭到底是由什么构成的？** 答案是铝、钛、铜、碳纤维和燃料。再去查这些材料在公开市场上的价格——**只占成品火箭售价的约 2%**。其余价格来自火箭一直以来的制造与销售方式，而不是材料本身。
  - 原图元素标注：`Titanium`、`Aluminium`、`Carbon fibre`、`Copper`、`Fuel` → `Materials: about 2% of the price`。
- **RULE**: *Split the problem into its parts and look at each one separately. The part that costs the most is often not the part you expected.*
  - 中文：把问题拆成各个部分，逐个审视。成本最高的那一部分，往往不是你原本以为的那个。

---

## 06｜Find the Real Goal（找到真正的目标）

人们常把“真正想要的东西”和“默认获取它的方式”混为一谈。一旦混淆，你只会在长得像第一个想法的方案里打转。

```text
A drill      ---\
A hook       ----+---> ( The hole in the wall )
A neighbour  ---/
```

- **案例（电钻 vs. 墙洞）**：营销界名言：“人们想要的不是电钻，而是墙上的洞。”以为自己想要电钻的人会花一下午对比电钻参数；清楚自己想要“洞”的人，可能会用无痕挂钩代替，或者直接找邻居借一把电钻。
- **RULE**: *Before you look for solutions, write down what you are really trying to achieve, in a way that does not mention any solution.*
  - 中文：在寻找方案之前，先把你真正想达成的目标写下来——**表述中不要提及任何具体方案**。

---

## 07｜Real Limits vs. Inherited Limits（真实限制 vs. 继承来的限制）

有些限制来自事实，你必须绕开或适应它；另一些来自习惯——很久以前某个人因为某个**如今已不存在的原因**定下规矩，后面的人再没问过就一直照做。

- **案例（祖母的小烤盘与火腿）**：一位女士烤火腿前总是把两端切掉，女儿问为什么，她说妈妈一直这么干。去问外婆，外婆大笑：当年她的烤盘太小放不下整条火腿，只好切掉两头。三代人严格遵守了一条只为一个小烤盘制定的规则。
- **RULE**: *When someone tells you "that is just how it is done", ask who first decided it and why. If the reason no longer applies, neither does the rule.*
  - 中文：当有人告诉你“规矩就是这样”时，问一句：**是谁最先决定的？当时为什么？** 如果理由已不再成立，规则也不再成立。

---

## 08｜Compare It to the Minimum（跟“最小版本”做对比）

一个极好用的检验法：如果从零开始，完成这件事**最简单、最便宜、最快**的版本长什么样？它和现状之间的差距，暴露了你现在的做法里有多少是“习惯”而非“必要”。

```text
Now:     [###|------------------ Pages nobody reads ------------------]
Minimum: [###] 20 minutes (3 numbers)
```

- **案例（10 页周五周报）**：一个人每周五下午花 3 个多小时写 10 页周报。去问这份报告到底给谁看、怎么用，才知道经理只取里面 **3 个数字**来做下周计划。最小版本只需要 **20 分钟**，剩下 3 小时都花在了没人看的页面上。
- **RULE**: *For anything that takes a lot of your time or money, work out the smallest version that would still do the job. Then ask why you are doing more than that.*
  - 中文：对于任何消耗你大量时间或金钱的事，先算出能把事办成的最小版本，再问问自己为什么要做比那更多的部分。

---

## 09｜Rebuild From the Ground Up（从地基重新搭建）

拆解只是前半截工作；后半截是在**不抄袭旧做法**的前提下，把事实重新组合成新答案。

```text
Scattered [ Facts ]  --->  Structured 3x3 Grid [ A new answer ]
```

- **案例（SpaceX 垂直制造与回收）**：发现火箭原材料只占 2% 后，马斯克并没有去想怎么“把火箭买便宜一点”，而是创办 SpaceX，自己买原材料、自研大部分部件，并在随后学会回收与复用火箭——旧厂商从来没这么做过，最终把发射成本降到同行的一小部分。材料一直很便宜，变的是“直接从材料重构”，而非“在旧流程里打补丁”。
- **RULE**: *Once you have the facts, design your answer from them alone. Compare it with how others do it only after it is finished.*
  - 中文：一旦掌握了事实，就**只用这些事实**设计你的答案。等方案完成后，再去和别人的做法对比。

---

## 10｜Explain It Simply（用大白话讲清楚）

如果你没法用朴素的语言解释一件事，说明你还没拆得足够彻底。**难懂的词和行话，往往正好遮盖了你理解中断的地方。**

```text
Hard words: o ~~(wavy dashed)~~> Lost
Plain words: o -----------------> Got it
```

- **案例（费曼的大一物理讲座）**：物理学家理查德·费曼（Richard Feynman）曾被要求给大一新生准备一堂讲某个高深物理难点的课。几天后他说自己做不到——他无法把它降到大一新生能听懂的水平，并认为这意味着“目前还没人真正理解它”。
- **RULE**: *Explain the problem out loud to someone who knows nothing about it. Whenever you get stuck or reach for a fancy word, you have found something you do not yet understand.*
  - 中文：把这个问题大声讲给一个完全不懂行的人听。**每当你卡住、或下意识想用高深词汇时，你就找到了一个自己还没真懂的地方。**

---

## 11｜Test Before You Trust It（相信前先做小测试）

从第一性原理推出来的答案，可靠程度完全取决于地基上的事实。如果其中一条“事实”其实是假设，再严密的推理也会整体塌陷。

```text
Plan --> [ Small test ] -- works --> ( Commit )
                        -- fails --> ( Stop )
```

- **案例（在家卖 `` `$30` `` 蛋糕）**：有人认真算账发现自己在家卖蛋糕能养活自己，但所有计算都压在一个未经证实的信念上：“附近的人愿意花 `` `$30` `` 买一个蛋糕。”辞职前，她完全可以先去周末市集摆几次摊做测试。如果没人买，损失的只是几个周末，而不是整份收入。
- **RULE**: *Find the one belief your new plan depends on most, and test it in a small, cheap way before you commit to the plan.*
  - 中文：找出你新计划**最依赖的那一个信念**，在正式投入之前，用一种小规模、低成本的方式先验证它。

---

## 12｜When Not to Use It（什么时候不该用第一性原理）

第一性原理既慢又耗精力。每件事都从头推导会让你什么都干不成——对大部分日常小事，“复制管用的做法”反而是对的（**你不需要从第一性原理推导怎么煮鸡蛋**）。

值得投入精力深挖的 **3 种情境**：
1. **你卡住了**：常规答案已经失效。
2. **决定很大、很难撤销**：试错成本极高。
3. **所有人都在做同一件事，却没人说得清为什么**。

- **RULE**: *Copy for small, everyday decisions. Save first principles thinking for the problems where you are stuck or where a lot is at stake.*
  - 中文：日常小决策直接复制经验；把第一性原理留给那些你卡住的问题，或者代价巨大的决定。

---

## 13｜Worked Case: No Time to Get Fit（实战案例 1：没时间健身）

- **表面困境**：Mark 想健身，但加班多、说自己“没时间”。在他脑海里，健身 = 办卡 + 开车去健身房 + 练 1 小时 × 每周 4 次（总计约 **6 小时/周**），排不开干脆彻底躺平。
- **拆出 3 个假设**：需要去健身房、需要练 1 小时、需要每周 4 次。
- **底层事实**：肌肉变强只需要“对抗逐渐增加的阻力”；心肺变强只需要“持续一段高强度做功”。**两条事实都没提到健身房。**
- **从零重建**：在家做自重训练，每次 20 分钟 × 每周 3 次（总计 **1 小时/周**），每次比上次稍微加一点难度，直接嵌进现有日程里。

---

## 14｜Worked Case: The Course She Did Not Need（实战案例 2：她不需要读的课程）

- **表面困境**：Sara 做客服想转行做营销，她默认必须先拿一个营销学历/证书——花费 **`` `$40,000` ``** 和 **2 年时间**，为此存了很久的钱。
- **验证事实**：她看了 30 个营销岗位 JD，并聊了 2 位招聘负责人。JD 上大多写了学历要求，但两位面试官说他们真正看重的是：**能证明你带得来客户的证据**。学历只是间接暗示，而不是证据本身。
- **路径对比**：
  - 旧路径：`Now` → `Qualification ($40,000 & 2 years)` → `Job`
  - 重建路径：`Now` → `One project (Free, a few months)` → `Job`
- **从零重建**：利用下班后的几个月晚上，免费帮一家本地小店跑一次小型营销活动，记录并量化结果，直接带着真实数据去面试。

---

## 15｜Why It Feels Uncomfortable（为什么这么做会让人尴尬）

在会议上问出最基础的问题——比如“我们为什么要这么做？”——一开始会让人显得反应慢、很天真，好像只有你漏掉了大家都懂的常识。

**大多数人就停在了这里**，不是因为问题错了，而是害怕显得笨。但现实往往是：周围的人同样不知道答案，只是像火腿故事里的那家人一样照搬前人。那种尴尬感，通常正是一个信号：**你问到了很久没人核查过的东西。**

- **RULE**: *Expect to feel awkward when you ask the basic questions. Ask them anyway, and notice how often nobody has an answer.*
  - 中文：预料到问基础问题会有些尴尬。**照问不误**，然后留意到底有多频繁其实没人答得上来。

---

## 16｜How to Break Down Any Problem on One Page（一页纸拆解任何问题）

把问题写在纸上，比留在脑子里容易拆得多，因为你能一眼看见所有信念。

1. **顶部写问题**：用一句话写清核心问题。
2. **列出所有信念**：在下面每行写一条你关于该问题的信念。
3. **划掉未核查项**：划掉每一条你没有亲自核查过的信念（假设）。
4. **圈出剩余事实**：把剩下的圈出来——这些才是你的事实。
5. **只用事实发散 3 个解法**：仅依赖被圈出的事实，写出 3 种不同的解决方式。

---

## 17｜Five Questions That Break an Assumption（破除假设的 5 个问题）

当你不确定某件事是事实还是假设时，用这 5 个问题过一遍：

1. **How do I know this is true?**（我怎么知道它是真的？）  
   如果答案是“大家都这么说”，那它就是个假设。
2. **Where did this belief come from?**（这个信念最初从哪儿来的？）  
   很多信念只是很久以前某一个人或某一次事件留下的。
3. **Who gains if I believe it?**（如果我相信它，谁会获益？）  
   能让别人赚钱的信念，尤其值得多看一眼。
4. **What would prove it wrong?**（什么能证明它是错的？）  
   如果你根本想不出任何能证伪它的证据，说明你从没真正核查过。
5. **What would I do if it were not true?**（如果它不是真的，我会怎么做？）  
   答案往往会直接暴露出你一直忽略的那个选项。

- **RULE**: *Before you make a big decision, run the belief it depends on most through all five questions.*
  - 中文：在做重大决定前，把你最依赖的那个信念完整过一遍这 5 个问题。
