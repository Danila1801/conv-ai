# Project map

The whole project on one page, as pictures. For the three of us: Antonia, Dan and Goktug.

This page is a picture of `WORKSPLIT.md`, `DESIGN.md` and `notebook/README.md`. It decides nothing. If it differs from one of them, that file wins and this page has to be fixed.

| Picture | What it answers |
| --- | --- |
| [1. What we build](#1-what-we-build) | What goes in, what the two agents do, what we measure |
| [2. One conversation](#2-one-conversation) | Who writes which message, and how a conversation stops |
| [3. The plan, day by day](#3-the-plan-day-by-day) | Who does what, by when, and what waits for what |
| [4. The notebook](#4-the-notebook) | Which file is whose, and where the points of the rubric are |
| [5. How the files hang together](#5-how-the-files-hang-together) | Which file to open for which question |

The colours mean the same in pictures 1 to 4:

```mermaid
%%{init: {"theme": "base", "flowchart": {"wrappingWidth": 300}, "themeVariables": {"primaryColor": "#FFFFFF", "primaryTextColor": "#17231F", "primaryBorderColor": "#2C6E5F", "lineColor": "#2C6E5F", "clusterBkg": "#F2F5F3", "clusterBorder": "#B7CCC5", "edgeLabelBackground": "#F2F5F3", "titleColor": "#17231F"}}}%%
flowchart LR
    g["Goktug"] ~~~ d["Dan"] ~~~ a["Antonia"] ~~~ x["all three"] ~~~ f[("a file")]
    classDef goktug fill:#17231F,stroke:#2C6E5F,color:#FFFFFF
    classDef dan fill:#2C6E5F,stroke:#2C6E5F,color:#FFFFFF
    classDef antonia fill:#A9D1C5,stroke:#2C6E5F,color:#17231F
    classDef all fill:#FFFFFF,stroke:#2C6E5F,color:#17231F,stroke-width:2px
    classDef file fill:#FFFFFF,stroke:#8FB3A8,color:#17231F,stroke-dasharray:4 3
    class g goktug
    class d dan
    class a antonia
    class x all
    class f file
```

Goktug has the agents and the conversations. Dan has the data and the automatic evaluation. Antonia has the human evaluation, the references and the framing (`WORKSPLIT.md`).

## Where we are

Snapshot of Fri 4 Dec 2026, 15:30. The live state is the board in `coordination/STATUS.md`.

- **On `main`:** the design (draft 3, not agreed by all three yet), the data section with the fixed list of 60 dialogues, the Beginner and both Experts, the conversation loop, and the notebook for the full run (`notebook/run_conversations.ipynb`).
- **Open:** pull request #9, a small follow-up to the data section.
- **Not started:** the full run (H), the counted metrics (F), the judge (G), the rating guide (I) and all text of the notebook.

Everything waits for the full run on Sat 5 Dec. Three things come before it:

1. Pull request #9 is merged.
2. All three of us say yes or no to the four choices in the table at the top of `DESIGN.md`.
3. Goktug and Dan decide who starts the run. One run only, so there is one results file.

## 1. What we build

A user asks something about a hotel or a restaurant. Two agents talk to each other and write one reply that could be sent back. We do this with two versions of the Expert and compare them.

```mermaid
%%{init: {"theme": "base", "flowchart": {"wrappingWidth": 300}, "themeVariables": {"primaryColor": "#FFFFFF", "primaryTextColor": "#17231F", "primaryBorderColor": "#2C6E5F", "lineColor": "#2C6E5F", "clusterBkg": "#F2F5F3", "clusterBorder": "#B7CCC5", "edgeLabelBackground": "#F2F5F3", "titleColor": "#17231F"}}}%%
flowchart TB
    pool[("DSTC11 Track 5<br/>test split<br/>1,762 usable dialogues")]
    pick["60 dialogues<br/>30 hotel, 30 restaurant<br/>seed 3407"]
    pool --> pick

    beg["Beginner<br/>sees the dialogue with<br/>the user, never a review"]
    exA["Expert A<br/>gets all 10 reviews<br/>of the place<br/>(about 50 sentences)"]
    exB["Expert B<br/>gets only the 10 review<br/>sentences closest to<br/>the user's last message"]
    beg <-->|"talks with"| exA
    beg <-->|"talks with"| exB

    conv[("120 conversations<br/>one final reply each<br/>conversations.jsonl")]

    subgraph S3["Evaluation of the final replies"]
        met["Counted metrics<br/>messages, tokens,<br/>how it stopped"]
        jud["LLM judge (Qwen2.5-3B)<br/>four criteria,<br/>every final reply"]
        hum["Human ratings<br/>30 conversations, chosen<br/>from the judge's scores,<br/>rated by all three"]
        agr["Agreement<br/>among the three of us<br/>and with the judge"]
        jud --> agr
        hum --> agr
    end

    res["Results and conclusions<br/>Expert A vs Expert B"]

    pick -->|"every dialogue runs twice,<br/>once with each Expert"| beg
    beg -->|"writes the final reply"| conv
    conv --> met
    conv --> jud
    conv --> hum
    met --> res
    jud --> res
    agr --> res

    classDef goktug fill:#17231F,stroke:#2C6E5F,color:#FFFFFF
    classDef dan fill:#2C6E5F,stroke:#2C6E5F,color:#FFFFFF
    classDef antonia fill:#A9D1C5,stroke:#2C6E5F,color:#17231F
    classDef all fill:#FFFFFF,stroke:#2C6E5F,color:#17231F,stroke-width:2px
    classDef file fill:#FFFFFF,stroke:#8FB3A8,color:#17231F,stroke-dasharray:4 3
    class beg,exA,exB goktug
    class pick,met,jud dan
    class agr antonia
    class hum,res all
    class pool,conv file
```

- Both agents are the same model, Qwen3-1.7B. Only one thing differs between Expert A and Expert B: which review text is in the prompt. So a difference in the results can be explained (`DESIGN.md`, section 3).
- The review sentences that the dataset marks as relevant go to neither Expert. The judge and we use them to check the final reply (`DESIGN.md`, section 2).
- The judge answers four questions about the final reply: appropriateness, aspect accuracy, sentiment accuracy (each 1 to 5) and request fulfilled (yes or no). We rate with the same four (`DESIGN.md`, sections 8 and 9).
- The 30 conversations we rate are 15 dialogues, each with both Experts: the 10 where the judge's scores for A and B differ most, and 5 at random (`DESIGN.md`, section 9).

## 2. One conversation

```mermaid
%%{init: {"theme": "base", "themeVariables": {"primaryTextColor": "#17231F", "actorBkg": "#17231F", "actorBorder": "#2C6E5F", "actorTextColor": "#FFFFFF", "actorLineColor": "#2C6E5F", "signalColor": "#2C6E5F", "signalTextColor": "#17231F", "labelBoxBkgColor": "#A9D1C5", "labelBoxBorderColor": "#2C6E5F", "labelTextColor": "#17231F", "loopTextColor": "#17231F", "noteBkgColor": "#FFFFFF", "noteBorderColor": "#2C6E5F", "noteTextColor": "#17231F"}}}%%
sequenceDiagram
    participant C as Code
    participant B as Beginner
    participant E as Expert A or B
    rect rgb(242, 245, 243)
    Note over B: sees the dialogue,<br/>never a review
    Note over E: sees the Beginner's<br/>messages and the reviews
    C->>B: one dialogue from the list of 60
    B->>E: Message 1, fixed text written by code:<br/>the dialogue, word for word, and<br/>"What do the reviews say about this?"
    E->>B: Message 2: what the reviews say,<br/>in two or three sentences
    alt the answer covers the user's last message
        B->>C: Message 3: the reply for the user,<br/>inside the answer tag
    else it does not
        B->>E: Message 3: one short follow-up question
        E->>B: Message 4: answer
        B->>C: Message 5: the reply, or one more round.<br/>Message 7 is the last one<br/>and has to be the reply
    end
    Note over C: finds the tag,<br/>cuts the reply out,<br/>stops
    end
```

- The shortest conversation has 3 messages. The cap is 7. A conversation that needed message 7 is marked "stopped by cap".
- Code decides that a conversation is over, not a model. So it always stops, and we can count how it stopped (`DESIGN.md`, section 5).
- Known weak point: in the third test run all 12 conversations had 3 messages. The Beginner never asked a follow-up question (`DESIGN.md`, section 1).

## 3. The plan, day by day

A row is the day a work package is due. An arrow means "needs the result of". The thick arrows are the longest chain: a day lost there is a day lost at the hand-in. There is no spare day.

```mermaid
%%{init: {"theme": "base", "flowchart": {"wrappingWidth": 300}, "themeVariables": {"primaryColor": "#FFFFFF", "primaryTextColor": "#17231F", "primaryBorderColor": "#2C6E5F", "lineColor": "#2C6E5F", "clusterBkg": "#F2F5F3", "clusterBorder": "#B7CCC5", "edgeLabelBackground": "#F2F5F3", "titleColor": "#17231F"}}}%%
flowchart TB
    subgraph FRI["Fri 4 Dec"]
        A["A - Design decisions<br/>Goktug"]
        C["C - Data and<br/>the 60 dialogues<br/>Dan"]
        D["D - Beginner<br/>and two Experts<br/>Goktug"]
        E["E - Conversation loop<br/>and stopping rule<br/>Goktug"]
    end
    subgraph SAT["Sat 5 Dec"]
        H["H - THE FULL RUN<br/>120 conversations<br/>on Kaggle<br/>Goktug"]
        F["F - Counted metrics<br/>and plots<br/>Dan"]
        G["G - LLM judge<br/>Dan"]
        I["I - Rating guide<br/>and rating sheet<br/>Antonia"]
    end
    subgraph SUN["Sun 6 Dec"]
        J["J - Human ratings<br/>30 conversations,<br/>about 1 hour<br/>all three"]
    end
    subgraph MON["Mon 7 Dec"]
        B["B - Questions<br/>to the TAs<br/>Antonia"]
        K["K - Agreement:<br/>us and the judge<br/>Antonia, code Dan"]
        L["L - Text:<br/>introduction<br/>Antonia"]
        M["M - Text: setup,<br/>methodology, run<br/>Dan"]
        N["N - Text: experimental<br/>setup and results<br/>Dan"]
    end
    subgraph TUE["Tue 8 Dec"]
        O["O - Text: conclusions<br/>Antonia drafts, all"]
        P["P - Reference check<br/>Antonia"]
        Q["Q - Final run,<br/>top to bottom<br/>Goktug"]
        R["R - Division of labour<br/>and AI-use statement<br/>all three"]
    end
    subgraph WED["Wed 9 Dec"]
        S["S - Final read,<br/>hand-in by 23:59<br/>all three"]
        T["T - Defence practice<br/>all three"]
    end
    DEF(["Oral defence<br/>Thu 10 or Fri 11 Dec"])

    A --> H
    C --> H
    D --> H
    E --> H
    H --> F
    H ==> G
    G ==> J
    I --> J
    J ==> K
    G --> K
    F --> N
    K ==> N
    N ==> O
    N --> Q
    O ==> S
    P --> S
    Q --> S
    R --> S
    S ==> DEF
    T --> DEF
    J ~~~ B
    J ~~~ L
    J ~~~ M
    N ~~~ P
    N ~~~ R

    classDef goktug fill:#17231F,stroke:#2C6E5F,color:#FFFFFF
    classDef dan fill:#2C6E5F,stroke:#2C6E5F,color:#FFFFFF
    classDef antonia fill:#A9D1C5,stroke:#2C6E5F,color:#17231F
    classDef all fill:#FFFFFF,stroke:#2C6E5F,color:#17231F,stroke-width:2px
    classDef run fill:#17231F,stroke:#A9D1C5,stroke-width:5px,color:#FFFFFF
    class A,D,E,Q goktug
    class C,F,G,M,N dan
    class B,I,K,L,O,P antonia
    class J,R,S,T,DEF all
    class H run
```

- The full run (H) is the step everything else waits for: F, G, J and K all need its file, `results/conversations.jsonl`.
- F and G do not wait with the code. They are built now on `results/pilot/pilot3_conversations.jsonl`, which has the final file format. They run on the full file when it is there.
- B has no arrow. Mon 7 Dec is the last useful day to post the questions. Until an answer comes, the defaults in `docs/ta-questions.md` hold.
- What "done" means for each letter is in `WORKSPLIT.md`.

## 4. The notebook

We hand in one .ipynb. While we work, each section is its own file in `notebook/sections/`, so two people never edit the same file. `notebook/build_notebook.py` joins them in the order of their names.

| File | Part of the assignment | Code | Text |
| --- | --- | --- | --- |
| `00_title.md` | Title, group, names | | all three |
| `01_introduction.md` | Introduction (2 points) | | Antonia |
| `02_setup.py` | Setup | Goktug | Dan |
| `03_data.py` | Setup | Dan | Dan |
| `04_methodology.py` | Methodology (4 points) | Goktug | Dan |
| `05_run.py` | Experimental setup (3 points) | Goktug | Dan |
| `06_metrics.py` | Experimental setup | Dan | Dan |
| `07_judge.py` | Experimental setup | Dan | Dan |
| `08_human_eval.py` | Experimental setup | Dan | Antonia |
| `09_results.py` | Results and discussion (4 points) | Dan | Dan |
| `10_conclusions.md` | Conclusions | | Antonia drafts, all |
| `11_division_and_ai_use.md` | Division of labour, AI-use statement | | all three |

The rubric has 15 points for the notebook. The last 2 are for presentation quality, over the whole notebook: code and text clearly written, and authored by the students. So every text cell is written by its owner, in their own words. The facts and numbers for the text are in `notebook/notes/`.

On 4 Dec the files `02` to `05` exist. The others are made by their owner when the work starts.

What the sections of the evaluation pass to each other. Every file in the picture is saved in `results/`:

```mermaid
%%{init: {"theme": "base", "flowchart": {"wrappingWidth": 300}, "themeVariables": {"primaryColor": "#FFFFFF", "primaryTextColor": "#17231F", "primaryBorderColor": "#2C6E5F", "lineColor": "#2C6E5F", "clusterBkg": "#F2F5F3", "clusterBorder": "#B7CCC5", "edgeLabelBackground": "#F2F5F3", "titleColor": "#17231F"}}}%%
flowchart LR
    s05["05_run.py<br/>runs the conversations"]
    s06["06_metrics.py<br/>counts"]
    s07["07_judge.py<br/>scores every reply"]
    hr[("human_ratings.csv<br/>our own ratings")]
    s08["08_human_eval.py<br/>agreement"]
    s09["09_results.py<br/>tables and figures"]
    s05 -->|"conversations.jsonl"| s06
    s05 -->|"conversations.jsonl"| s07
    s07 -->|"judge_scores.csv"| s08
    hr --> s08
    s06 --> s09
    s07 --> s09
    s08 --> s09

    classDef goktug fill:#17231F,stroke:#2C6E5F,color:#FFFFFF
    classDef dan fill:#2C6E5F,stroke:#2C6E5F,color:#FFFFFF
    classDef file fill:#FFFFFF,stroke:#8FB3A8,color:#17231F,stroke-dasharray:4 3
    class s05 goktug
    class s06,s07,s08,s09 dan
    class hr file
```

## 5. How the files hang together

```mermaid
%%{init: {"theme": "base", "flowchart": {"wrappingWidth": 300}, "themeVariables": {"primaryColor": "#FFFFFF", "primaryTextColor": "#17231F", "primaryBorderColor": "#2C6E5F", "lineColor": "#2C6E5F", "clusterBkg": "#F2F5F3", "clusterBorder": "#B7CCC5", "edgeLabelBackground": "#F2F5F3", "titleColor": "#17231F"}}}%%
flowchart TB
    canvas["Canvas<br/>assignment and rubric"]
    course["course/<br/>slides, papers,<br/>notebooks 1 to 5"]
    brief["docs/project-brief.md<br/>the assignment in our<br/>words, the data facts"]
    evid["docs/evidence.md<br/>the course page<br/>behind each choice"]
    pilots["pilot/, results/pilot/<br/>the test runs and<br/>what they showed"]
    taq["docs/ta-questions.md<br/>open questions, each<br/>with our default"]
    design["DESIGN.md<br/>every decision<br/>with its reason"]
    notes["notebook/notes/<br/>facts and numbers<br/>for the text"]
    sections["notebook/sections/<br/>the notebook,<br/>one file per section"]
    results[("results/<br/>saved conversations<br/>and scores")]
    final[("final.ipynb<br/>what we hand in")]
    split["WORKSPLIT.md<br/>who does what,<br/>by when"]
    status["coordination/STATUS.md<br/>the board, and what<br/>waits on whom"]

    canvas --> brief
    course --> evid
    brief --> design
    evid --> design
    pilots --> design
    taq -.-> design
    design --> sections
    notes --> sections
    sections --> results
    sections --> final
    split --> status

    classDef key fill:#2C6E5F,stroke:#2C6E5F,color:#FFFFFF
    classDef plain fill:#FFFFFF,stroke:#2C6E5F,color:#17231F
    classDef file fill:#FFFFFF,stroke:#8FB3A8,color:#17231F,stroke-dasharray:4 3
    class design,status,split key
    class canvas,brief,taq,course,evid,pilots,notes,sections plain
    class final,results file
```

In this picture the colour is not a person. The three green boxes are the ones to open first:

| If you want to know | Open |
| --- | --- |
| Where we are and what waits on you | `coordination/STATUS.md` |
| What is yours and when it is due | `WORKSPLIT.md` |
| Why we built it this way (the oral defence asks this) | `DESIGN.md` |

The dotted arrow: an answer from the TAs can change a default in `DESIGN.md`.
