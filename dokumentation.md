# Page 1

![Page 1](assets\dokumentation\page-1.png)



## OCR Table 1

| LangChain |   |   |   |   | Dialog |   | och Komplett Agent: |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Dokumentation |   |   |   |   |   |   |   |
| Introduktion |   |   |   |   |   |   |   |
| Valkommen |   |   | till | dokumentationen |   |   | for LangChain Dialog modulart Python-projekt Agent, ett |
| byggt | med |   | LangChain |   | och | LangGraph | for skapa avancerad konversationell Al-agent. att en |
| Projektet |   | realiserar |   |   | "chain en |   | of prompts"-arkitektur dar huvudagent hanterar en |
| anvandardialogen, |   |   |   |   | medan | parallella | (t.ex. LLM-kedjor analyserar inputen intentioner och |
| entiteter), |   | genererar |   |   | minne |   | och skapar spekulationstrad fér framtida dialogprogression. All |
| data | aggregeras |   |   | som | underlag |   | for huvudagenten, vilket mdjliggér proaktiva, kontextuella |
| och | skalbara |   | interaktioner. |   |   |   |   |
| Projektmal |   |   |   |   |   |   |   |
| Huvudfunktionalitet: + |   |   |   |   |   | stateful En | dialogloop med realtidsanalys, minneshantering och |
| prediktiv |   |   | progression. |   |   |   |   |
| Tekniska + |   |   | héjdpunkter: |   |   | Anvander | LangGraph orkestrering multi-actor-fléden, av |
| RunnableParallel |   |   |   |   | fér simultan |   | analys, och checkpoints fér robust for minne. Designat |
| skalbarhet |   |   | produktionsmiljéer. i |   |   |   |   |
| Anvandningsfall: + |   |   |   |   | Chatbots, |   | kundsupport-agenter, interaktiva eller simulering assistenter |
| av | multi-turn-konversationer. |   |   |   |   |   |   |
| Aktuell + |   | version: |   | Baserad |   |   | pa LangChain och LangGraph (uppdaterat med 0.2.0 0.0.38 |
| 2025-basta |   |   | praktiker |   |   | for | multi-agent-system). |
| Projektet |   | ar | inspirerat |   | av | officiella | LangGraph-tutorials och community-exempel, med |
| fokus | pa | stateful |   | multi-agent-arkitekturer. |   |   | For 2025-uppdateringar, inkludera vi |
| checkpoints |   |   | fér | kort- | och | langsiktigt | minne, rekommenderas i LangGraph's multi- som |
| agent-guider. |   |   |   | langchain-ai.github.io |   |   |   |
| Arkitektur |   |   |   |   |   |   |   |
LangChain Dialog Agent: Utférlig och Komplett
Dokumentation

Introduktion

```
Valkommen till dokumentationen for LangChain Dialog Agent, ett modulart Python-projekt
byggt med LangChain och LangGraph for att skapa en avancerad konversationell Al-agent.
```
Projektet realiserar en "chain of prompts"-arkitektur dar en huvudagent hanterar
anvandardialogen, medan parallella LLM-kedjor analyserar inputen (t.ex. intentioner och
entiteter), genererar minne och skapar spekulationstrad fér framtida dialogprogression. All
```
data aggregeras som underlag for huvudagenten, vilket mdjliggér proaktiva, kontextuella

```
och skalbara interaktioner.

Projektmal

+ Huvudfunktionalitet: En stateful dialogloop med realtidsanalys, minneshantering och
prediktiv progression.

```
+ Tekniska héjdpunkter: Anvander LangGraph for orkestrering av multi-actor-fléden,
RunnableParallel fér simultan analys, och checkpoints fér robust minne. Designat for
```
skalbarhet i produktionsmiljéer.

+ Anvandningsfall: Chatbots, kundsupport-agenter, interaktiva assistenter eller simulering
av multi-turn-konversationer.

+ Aktuell version: Baserad pa LangChain 0.2.0 och LangGraph 0.0.38 (uppdaterat med
```
2025-basta praktiker for multi-agent-system).

```
Projektet ar inspirerat av officiella LangGraph-tutorials och community-exempel, med
fokus pa stateful multi-agent-arkitekturer. For 2025-uppdateringar, inkludera vi
checkpoints fér kort- och langsiktigt minne, som rekommenderas i LangGraph's multi-

agent-guider. langchain-ai.github.io —_github.com

Arkitektur

---

# Page 2

![Page 2](assets\dokumentation\page-2.png)



## OCR Table 1

| Arkitekturen |   |   | ar | uppbyggd |   | kring | StateGraph LangGraph, hanterar delat i ett state- en som |
| --- | --- | --- | --- | --- | --- | --- | --- |
| objekt |   | (t.ex. | input, |   | analys, | minne, | och output). Flédet sekventiellt med progression ar |
| parallella |   | grenar |   | for | effektivitet: |   |   |
| Hég-Niva |   |   | Oversikt |   |   | (Textbaserat | Diagram) |
|   |   |   |   |   |   |   | x |
|   | t ext |   |   |   |   |   | = Packa Minimera ini Kopiera upp |
|   | Anvandarinput |   |   |   | — | [StateGraph | Entry] |
|   |   |   |   |   | 4 |   |   |
|   |   |   | [Nod: |   | Analys |   | (Parallell)] |
|   |   |   |   |   | 4 | (RunnableParallel: | Intention, Entiteter, Sentiment) |
|   |   |   | [Nod: |   | Minnesgenerering |   | ] (Checkpointer Vektorstore) + |
|   |   |   |   |   | 4 | (Summering | Embedding-lagring) + |
|   |   |   | [Nod: |   | Progression |   | ] (Spekulationstrad) |
|   |   |   |   |   | 4 | (Tree-of-Thoughts: | scenarier med Generera 3+ |
|   | sannolikheter) |   |   |   |   |   |   |
|   |   |   | [Nod: |   | Huvudagent |   | (RunnableLambda LLM)] + |
|   |   |   |   |   | 4 | (Aggregerad | Svar) kontext — |
|   | [Output |   | till | Anvandare] |   |   | tillbaka vid input Loopa <— ny |
| State: + |   | En | dataclass |   | med |   | faltsom input: analysis: dict, str, str, memory: |
|   | progression: |   |   | dict, |   | output: | str,och historik. list messages: |
| + | Parallellism: |   |   | Anvander |   | RunnableParallel | for analysnoden minimera latens. att |
| + | Minneshantering: |   |   |   | Kombinerar |   | fér fér korttids-checkpoints och FAISS InMemorySaver |
|   | langsiktigt |   | vektorminne, |   |   |   | for enligt basta praktiker multi-agent-system. github.com |
| Spekulationstrad: + |   |   |   |   | Implementerat |   | Tree-of-Thoughts (ToT)-variant, som en genererar |
| JSON-trad |   |   | med | grenar |   | for | prediktiva scenarier. |
| Skalbarhet: + |   |   | Stéd |   | fér | multi-threaded | for execution via LangGraph's checkpointer, lampligt |
|   | produktion |   | med | PostgreSQL-backends. |   |   | github.com |
| For | mer | komplexa |   | multi-agent-scenarier |   |   | (t.ex. team), hierarkiska kan detta utékas med |
| supervisor-noder. |   |   |   |   | github.com |   |   |
| Installation |   |   |   | och |   | Setup |   |
Arkitekturen ar uppbyggd kring en StateGraph i LangGraph, som hanterar ett delat state-
objekt (t.ex. input, analys, minne, progression och output). Flédet ar sekventiellt med

```
parallella grenar for effektivitet:

```
Hég-Niva Oversikt (Textbaserat Diagram)

t x ini = O
ext Minimera Packa upp Kopiera

Anvandarinput — [StateGraph Entry]
4
[Nod: Analys (Parallell)]
4 (RunnableParallel: Intention, Entiteter, Sentiment)
[Nod: Minnesgenerering (Checkpointer + Vektorstore) ]
4 (Summering + Embedding-lagring)
[Nod: Progression (Spekulationstrad) ]
4 (Tree-of-Thoughts: Generera 3+ scenarier med
sannolikheter)
[Nod: Huvudagent (RunnableLambda + LLM)]
4 (Aggregerad kontext — Svar)
```
[Output till Anvandare] <— Loopa tillbaka vid ny input

```
+ State: En dataclass med faltsom input: str, analysis: dict, memory: str,

progression: dict, output: str,och messages: list fOr historik.
```
+ Parallellism: Anvander RunnableParallel for analysnoden for att minimera latens.

```
+ Minneshantering: Kombinerar InMemorySaver fér korttids-checkpoints och FAISS fér

```
langsiktigt vektorminne, enligt basta praktiker for multi-agent-system. github.com

```
+ Spekulationstrad: Implementerat som en Tree-of-Thoughts (ToT)-variant, genererar

```
JSON-trad med grenar for prediktiva scenarier.

+ Skalbarhet: Stéd fér multi-threaded execution via LangGraph's checkpointer, lampligt for

```
produktion med PostgreSQL-backends. github.com

For mer komplexa multi-agent-scenarier (t.ex. hierarkiska team), kan detta utékas med

supervisor-noder. github.com

Installation och Setup

---

# Page 3

![Page 3](assets\dokumentation\page-3.png)



## OCR Table 1

| Forutsattningar |   |   |   |   |   |   |   |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Python + |   | 3.10+ | (testat |   | med | 3.12.3). |   |
| En + | OpenAl |   | API-nyckel |   | (eller | annan | LLM-provider). |
| Git + | for | kloning |   | (valfritt). |   |   |   |
|   |   |   |   | Installation |   |   |   |
| 1. | Kloning/Strukturering: |   |   |   |   |   |   |
Forutsattningar
+ Python 3.10+ (testat med 3.12.3).
+ En OpenAl API-nyckel (eller annan LLM-provider).

```
+ Git for kloning (valfritt).

Steg-for-Steg Installation

### 1. Kloning/Strukturering:

```

---

# Page 4

![Page 4](assets\dokumentation\page-4.png)



## OCR Table 1

|   | Skapa + |   | mappen |   | langchain_dialog_agent |   | fran och kopiera projektstrukturen tidigare |
| --- | --- | --- | --- | --- | --- | --- | --- |
|   | (se | nedan |   | for | uppdaterad |   | struktur med |
|   | Alternativt: + |   |   | git | clone | <repo> | du laddar till GitHub. om upp |
| 2. | Beroenden: |   |   |   |   |   |   |
|   | Uppdaterad + |   |   | requirements.txt |   |   | (inklusive checkpoints): |
|   |   |   |   |   |   |   | 5 y |
|   |   | text |   |   |   |   | Minimera Kopiera upp |
|   |   | langchain |   |   |   |   |   |
|   |   | langgraph: |   |   | -0.38 |   |   |
|   |   | langchain_openai==0.1.0 |   |   |   |   |   |
|   |   | faiss-cpu==1.8.0 |   |   |   |   |   |
|   |   | python-dotenv==1.0.1 |   |   |   |   |   |
|   |   | langgraph-checkpoint-postgres==0.1.0 |   |   |   |   | For skalbart minne (valfritt) # |
|   |   |   | pip | install | -r | requirements.txt. |   |
| 3. | Miljévariabler: |   |   |   |   |   |   |
|   | Skapa + |   | .env: |   |   |   |   |
|   |   |   |   |   |   |   | x 0 |
|   |   |   |   |   |   |   | Kopiera Packa upp |
|   |   | OPENAI_API_KEY=sk-... |   |   |   |   | Din nyckel # |
|   |   | POSTGRES_URL=postgresql://user:pass@localhost/db |   |   |   |   | langsiktigt # Fér |
|   |   | minne |   | (valfritt) |   |   |   |
| 4. | Initialisering: |   |   |   |   |   |   |
|   | K6r + | python |   | src/main.py |   |   | fdr testdialog. en |
|   | For + | produktion: |   |   | Anvand |   | for eller Streamlit web-granssnitt. uvicorn github.com |
| Uppdaterad |   |   |   | Projektstruktur |   |   |   |
| Med | férbattringar |   |   | fran | 2025-basta |   | (t.ex. checkpointer-integration): praktiker |
|   |   |   |   |   |   |   | x |
|   | text |   |   |   |   |   | = Packa Minimera Kopiera upp |
+ Skapa mappen langchain_dialog_agent och kopiera projektstrukturen fran tidigare

```
(se nedan for uppdaterad struktur med memory-forbattringar).
+ Alternativt: git clone <repo> om du laddar upp till GitHub.

### 2. Beroenden:

```
+ Uppdaterad requirements.txt (inklusive checkpoints):

y

5
text *“ Minimera ™~ Packa upp O Kopiera

langchain +2.0

langgraph: -0.38

langchain_openai==0.1.0

faiss-cpu==1.8.0

python-dotenv==1.0.1

langgraph-checkpoint-postgres==0.1.0 # For skalbart minne (valfritt)

+K6r: pip install -r requirements.txt.

### 3. Miljévariabler:

+ Skapa .env:

x »)
“ Minimera Packa upp 0 Kopiera

OPENAI_API_KEY=sk-... # Din nyckel
POSTGRES_URL=postgresql://user:pass@localhost/db # Fér langsiktigt
minne (valfritt)

### 4. Initialisering:
+ K6r python src/main.py fdr en testdialog.

```
+ For produktion: Anvand uvicorn eller Streamlit for web-granssnitt. github.com

```
Uppdaterad Projektstruktur

Med férbattringar fran 2025-basta praktiker (t.ex. checkpointer-integration):

x = [e)
text Minimera Packa upp Kopiera

---

# Page 5

![Page 5](assets\dokumentation\page-5.png)



## OCR Table 1

|   | langchain_dialog_agent/ |   |   |   |   |   |   |
| --- | --- | --- | --- | --- | --- | --- | --- |
|   |   | src/ |   |   |   |   |   |
|   |   |   | __init__.py |   |   |   |   |
|   |   |   | main.py |   |   |   | Entrypoint med checkpointer 4 |
|   |   |   | agent.py |   |   |   | Huvudagent med kontextaggregering # |
|   |   |   | analyzers.py |   |   |   | Parallell analys (utékad med sentiment) # |
|   |   |   | memory |   | .py |   | Minnesgenerering med d# InMemorySaver + |
|   | FAISS |   |   |   |   |   |   |
|   |   |   | progression.py |   |   |   | Spekulationstrad med ToT-prompt |
|   |   | config/ |   |   |   |   |   |
|   |   |   |   |   |   |   | Alla (utékade f6r JSON-output) prompts d# |
|   |   | tests/ |   |   |   |   | Enhetstester (t.ex. fér # Ny: state- |
|   | uppdateringar) |   |   |   |   |   |   |
|   |   |   | test_agent.py |   |   |   |   |
|   |   | docs/ |   |   |   |   | dokumentation d# Ny: Denna |
|   |   |   | architecture.md |   |   |   |   |
|   |   | README | .md |   |   |   | é6versikt # Kort |
|   |   | -gitignore |   |   |   |   | __pycache__ # Ignorera .env, |
| Komponenter |   |   |   |   | (Djupdykning) |   |   |
| Varje | modul |   | ar sjalvstandig |   |   | men | integreras via LangGraph. Kodexempel inkluderar |
| uppdateringar |   |   | for | memory-checkpoints. |   |   |   |
| 1. | src/main.py |   |   | (Entrypoint) |   |   |   |
| Ansvar: + |   | Initierar |   | LLM, | state, |   | fér graph och kér interaktiv loop. Anvander MemorySaver |
| stateful |   | execution. |   |   |   |   |   |
| Nyckeluppdatering: + |   |   |   |   | Lagger |   | for till checkpointer multi-turn-konversationer. github.com |
| Kodexempel + |   |   | (uppdaterat): |   |   |   |   |
|   |   |   |   |   |   |   | xX =) |
|   |   |   |   |   |   |   | Kopiera Packa Minimera Kor upp |
|   | import |   |   |   |   |   |   |
|   | os |   |   |   |   |   |   |
langchain_dialog_agent/

src/
__init__.py
main.py 4 Entrypoint med checkpointer
agent.py # Huvudagent med kontextaggregering
analyzers.py # Parallell analys (utékad med sentiment)
memory .py d# Minnesgenerering med InMemorySaver +
## Faiss
progression.py d# Spekulationstrad med ToT-prompt
config/
prompts. py d# Alla prompts (utékade f6r JSON-output)
tests/ # Ny: Enhetstester (t.ex. fér state-
uppdateringar)
test_agent.py
docs/ d# Ny: Denna dokumentation

architecture.md
requirements. txt

-env
README .md # Kort é6versikt
-gitignore # Ignorera .env, __pycache__

Komponenter (Djupdykning)
Varje modul ar sjalvstandig men integreras via LangGraph. Kodexempel inkluderar

```
uppdateringar for memory-checkpoints.

### 1. src/main.py (Entrypoint)

```
+ Ansvar: Initierar LLM, state, graph och kér interaktiv loop. Anvander MemorySaver fér

stateful execution.
```
+ Nyckeluppdatering: Lagger till checkpointer for multi-turn-konversationer. github.com

```
+ Kodexempel (uppdaterat):

xX =)
(python * Minimera ~~ Packa upp D Kor ) Kopiera

```
import
```
os

---

# Page 6

![Page 6](assets\dokumentation\page-6.png)



## OCR Table 1

| trom | dotenv |   | import |   | Lload_dotenv |   |   |
| --- | --- | --- | --- | --- | --- | --- | --- |
| from | langchain_openai |   |   |   | import |   | ChatOpenAI |
| from | langgraph.graph |   |   |   | import |   | StateGraph, END |
| from | langgraph.checkpoint.memory |   |   |   |   |   | import MemorySaver for stateful # Ny |
| from | typing |   | import | TypedDict, |   |   | Annotated |
| from | src.agent |   |   | import | create_agent_node |   |   |
| from | src.analyzers |   |   |   | import | analyze_dialog_node |   |
| from | src.memory |   |   | import | generate_memory_node |   |   |
| from | src.progression |   |   |   | import |   | generate_progression_node |
| load_dotenv() |   |   |   |   |   |   |   |
| llm | ChatOpenAI(model="gpt-40-mini", = |   |   |   |   |   |   |
| api_key=os.getenv("OPENAI_API_KEY") |   |   |   |   |   |   | ) |
| checkpointer |   |   | = | MemorySaver() |   |   | Stateful minne # |
| class | AgentState(TypedDict): |   |   |   |   |   | Typed for typ-sakerhet # state |
|   | input: | str |   |   |   |   |   |
|   | analysis: |   | dict |   |   |   |   |
|   | memory: |   | Annotated[str, |   |   | "Sammanfattning | historik"] av |
|   | progression: |   |   | dict |   |   |   |
|   | output: |   | str |   |   |   |   |
|   | messages: |   | Annotated[list, |   |   |   | "Konversationshistorik"] Fér checkpoints ## |
| # | Bygg | graph |   |   |   |   |   |
| workflow |   | StateGraph(AgentState) = |   |   |   |   |   |
| workflow.add_node("analyze", |   |   |   |   |   |   | analyze_dialog_node) |
| workflow.add_node("memory", |   |   |   |   |   |   | generate_memory_node) |
| workflow.add_node("progression", |   |   |   |   |   |   | generate_progression_node) |
| workflow.add_node("agent", |   |   |   |   |   | create_agent_node) |   |
| workflow.set_entry_point("analyze") |   |   |   |   |   |   |   |
|   |   |   |   |   |   |   | “memory") |
| workflow.add_edge("memory", |   |   |   |   |   |   | "progression") |
| workflow.add_edge("progression", |   |   |   |   |   |   | "“agent") |
| workflow.add_edge("agent", |   |   |   |   |   | END) |   |
| app | workflow.compile(checkpointer=checkpointer) = |   |   |   |   |   | Kompilerar med minne # |
| Testloop # |   |   | (stateful) |   |   |   |   |
| if | __name__ |   | == | "__main__ |   |   |   |
|   | config | = | {"configurable": |   |   |   | {"thread_id": multi- # For |
| session |   |   |   |   |   |   |   |
```
trom dotenv import Lload_dotenv

from langchain_openai import ChatOpenAI

from langgraph.graph import StateGraph, END

from langgraph.checkpoint.memory import MemorySaver # Ny for stateful
from typing import TypedDict, Annotated

from src.agent import create_agent_node

from src.analyzers import analyze_dialog_node

from src.memory import generate_memory_node

from src.progression import generate_progression_node

```
load_dotenv()

llm = ChatOpenAI(model="gpt-40-mini",
api_key=os.getenv("OPENAI_API_KEY") )
checkpointer = MemorySaver() # Stateful minne

```
class AgentState(TypedDict): # Typed state for typ-sakerhet
```
input: str
analysis: dict
memory: Annotated[str, "Sammanfattning av historik"]
progression: dict
output: str
messages: Annotated[list, "Konversationshistorik"] ## Fér checkpoints

# Bygg graph

workflow = StateGraph(AgentState)
workflow.add_node("analyze", analyze_dialog_node)
workflow.add_node("memory", generate_memory_node)
workflow.add_node("progression", generate_progression_node)
workflow.add_node("agent", create_agent_node)
workflow.set_entry_point("analyze")

workflow.add_edge("“analyze", “memory")
workflow.add_edge("memory", "progression")
workflow.add_edge("progression", "“agent")

workflow.add_edge("agent", END)
app = workflow.compile(checkpointer=checkpointer) # Kompilerar med minne

# Testloop (stateful)
```
if __name__ == "__main__

config = {"configurable": {"thread_id": "“session_1"3} # For multi-
```
session

---

# Page 7

![Page 7](assets\dokumentation\page-7.png)



## OCR Table 1

|   |   | state |   | = |   |   | “), “messages”: |
| --- | --- | --- | --- | --- | --- | --- | --- |
|   |   | while |   | state["input"] |   |   | "exit": != |
|   |   |   | result |   | app.invoke(state, = |   | config) |
|   |   |   | print("Svar:", |   |   |   | result["output"]) |
|   |   |   | state |   | {"input": = |   | input("Nasta "), input: "messages": |
|   | result["messages"]} |   |   |   |   |   |   |
| 2. | src/agent.py |   |   | (Huvudagent) |   |   |   |
| Ansvar: + |   | Genererar |   |   | svar | med | aggregerad kontext. Anvander create_react_agent |
| tool-anvandning |   |   |   | om | utdkat. |   |   |
| Integration: + |   |   | Tar | emot | state | och | lagger till output |
|   |   |   |   |   |   |   | . |
| Kodexempel + |   |   | (uppdaterat |   |   | med | historik): |
|   |   |   |   |   |   |   | D 5 y = |
|   | python |   |   |   |   |   | K6ér Minimera Kopiera upp |
|   | from | langchain_core.prompts |   |   |   |   | import ChatPromptTemplate |
|   | from | langchain_openai |   |   |   |   | import ChatOpenAI |
|   | from | typing |   | import |   | TypedDict |   |
|   | from | config.prompts |   |   |   | import | AGENT_PROMPT |
|   | 1lm | = | ChatOpenAI(model="gpt-40-mini") |   |   |   |   |
|   | def | create_agent_node(state: |   |   |   |   | TypedDict) TypedDict: -> |
|   |   | chain |   | AGENT_PROMPT = |   |   | | 11m |
|   |   | context |   | = | f"Analys: |   | {state['analysis']}\nMinne: |
|   |   |   |   |   |   |   | {state['progression']}\nHistorik: |
|   |   | output |   | chain.invoke({"input": = |   |   | state["input"], |
|   | context?) |   | .content |   |   |   |   |
|   |   | state["output"] |   |   |   | = | output |
|   |   | state["messages"].append({"role": |   |   |   |   | "assistant", "content": |
|   |   | return |   | state |   |   |   |
| 3. | src/analyzers.py |   |   |   | (Parallell |   | Analys) |
| Ansvar: + |   |   | simultana |   | chains |   | for och Output: Strukturerad intention, entiteter sentiment. |
|   | ICON |   |   |   |   |   |   |
```
state = {"1nput™: input("Anvandarinput: “), “messages”: LI
while state["input"] != "exit":
```
result = app.invoke(state, config)
print("Svar:", result["output"])
```
state = {"input": input("Nasta input: "), "messages":
result["messages"]}

### 2. src/agent.py (Huvudagent)

+ Ansvar: Genererar svar med aggregerad kontext. Anvander create_react_agent for

```
tool-anvandning om utdkat.
+ Integration: Tar emot state och lagger till output .

+ Kodexempel (uppdaterat med historik):

y = 5
python * Minimera ~ Packa upp D K6ér -) Kopiera

## (Nn

```
from langchain_core.prompts import ChatPromptTemplate
from langchain_openai import ChatOpenAI

from typing import TypedDict

from config.prompts import AGENT_PROMPT

```
1lm = ChatOpenAI(model="gpt-40-mini")

```
def create_agent_node(state: TypedDict) -> TypedDict:

```
chain = AGENT_PROMPT | 11m

```
context = f"Analys: {state['analysis']}\nMinne:
{state['memory']}\nProgression: {state['progression']}\nHistorik:
{fstate['messages'][-3:]}"

output = chain.invoke({"input": state["input"], "context":
```
context?) .content

state["output"] = output

```
state["messages"].append({"role": "assistant", "content": output?)

return state

### 3. src/analyzers.py (Parallell Analys)

+ Ansvar: K6r simultana chains for intention, entiteter och sentiment. Output: Strukturerad
## Icon

```

---

# Page 8

![Page 8](assets\dokumentation\page-8.png)



## OCR Table 1

| Nyckeluppdatering: + |   |   |   |   | Lagg | till | fler parallella runnables for skalbarhet. datacamp.com |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Kodexempel: + |   |   |   |   |   |   |   |
|   |   |   |   |   |   |   | 5 y |
|   | python |   |   |   |   |   | Minimera Packa Kopiera Kor upp |
|   | from | langchain_core.runnables |   |   |   |   | import RunnableParallel |
|   | from | langchain_core.prompts |   |   |   |   | import ChatPromptTemplate |
|   | from | langchain_openai |   |   |   |   | import ChatOpenAI |
|   | from | config.prompts |   |   |   | import | INTENTION_PROMPT, ENTITY_PROMPT # |
|   | 1llm | = | ChatOpenAI(model="gpt-4o0-mini") |   |   |   |   |
|   | def | analyze_intention(text: |   |   |   |   | str) str: -> |
|   |   | return |   | (INTENTION_PROMPT |   |   | | llm).invoke({"text": text}).content |
|   | def | analyze_entities(text: |   |   |   |   | str) str: -> |
|   |   | # | Liknande |   | fér | entiteter |   |
|   |   | return |   | "JSON |   | med entiteter" |   |
|   | def | analyze_dialog_node(state) |   |   |   |   | : |
|   |   | parallel |   |   | RunnableParallel( = |   |   |
|   |   |   | intention=lambda |   |   |   | analyze_intention(s["input"]), s: |
|   |   |   | entities=lambda |   |   |   | analyze_entities(s["input"]), s: |
|   |   |   | sentiment=lambda |   |   |   | "JSON med sentiment" # Ny s: |
|   |   | ) |   |   |   |   |   |
|   |   | state["analysis"] |   |   |   |   | parallel.invoke(state) = |
|   |   | return |   | state |   |   |   |
| 4. | src/memory.py |   |   |   | (Minnesgenerering) |   |   |
| Ansvar: + |   | Summerar |   |   | historik, |   | embeddings och lagrar i FAISS. Anvander genererar |
```
+ Nyckeluppdatering: Lagg till fler parallella runnables for skalbarhet. datacamp.com

```
+ Kodexempel:

y
python * Minimera

5
Packa upp 4 Kor O

```
from langchain_core.runnables import RunnableParallel

from langchain_core.prompts import ChatPromptTemplate

from langchain_openai import ChatOpenAI

from config.prompts import INTENTION_PROMPT, ENTITY_PROMPT # Utékad

```
1llm = ChatOpenAI(model="gpt-4o0-mini")

```
def analyze_intention(text: str) -> str:
return (INTENTION_PROMPT | llm).invoke({"text": text}).content

def analyze_entities(text: str) -> str:
```
# Liknande fér entiteter
```
return "JSON med entiteter"

def analyze_dialog_node(state) :

```
parallel = RunnableParallel(
intention=lambda s: analyze_intention(s["input"]),
entities=lambda s: analyze_entities(s["input"]),
sentiment=lambda s: "JSON med sentiment" # Ny

)

state["analysis"] = parallel.invoke(state)

```
return state

```
Kopiera

### 4. src/memory.py (Minnesgenerering)

+ Ansvar: Summerar historik, genererar embeddings och lagrar i FAISS. Anvander

ehacknaintar fAr narcictancna

---

# Page 9

![Page 9](assets\dokumentation\page-9.png)



## OCR Table 1

| Nyckeluppdatering: + |   |   |   |   | Integrera |   | for effektivitet. och trimma historik MemorySaver |
| --- | --- | --- | --- | --- | --- | --- | --- |
|   | angsiktigt: |   | PostgreSQL-support. |   |   |   | github.com github.com |
| Kodexempel: + |   |   |   |   |   |   |   |
|   |   |   |   |   |   |   | ~ |
|   |   |   |   |   |   |   | > > y |
|   | python |   |   |   |   |   | “ ~ Packa Kr Kopiera upp |
|   | from | langchain_community.vectorstores |   |   |   |   | import FAISS |
|   | from | langchain_openai |   |   |   | import | OpenAIEmbeddings |
|   | from | langchain_core.prompts |   |   |   |   | import ChatPromptTemplate |
|   | from | config.prompts |   |   |   | import | MEMORY_PROMPT |
|   | embeddings |   |   | OpenAIEmbeddings() = |   |   |   |
|   | vectorstore |   |   | FAISS.from_texts(["Initial"], = |   |   | embeddings) |
|   | llm | = |   |   |   |   |   |
|   | memory_chain |   |   | = | MEMORY_PROMPT |   | | llm |
|   | def |   |   |   |   |   |   |
|   |   | history |   | = | "\n".join([m["content"] |   | for in state["messages"][-5:]]) m |
|   | Trimma # |   |   |   |   |   |   |
|   |   | summary |   | memory_chain.invoke({"history": = |   |   | history}) .content |
|   |   | vectorstore.add_texts([summary] |   |   |   |   | ) |
|   |   | state["memory"] |   |   |   | summary = |   |
|   |   | return |   | state |   |   |   |
| 5. | src/progression.py |   |   |   |   | (Dialogprogression) |   |
| Ansvar: + |   | Genererar |   |   | spekulationstrad |   | med 3+ (scenarier sannolikheter). + grenar |
UU er rer per ereeniees

```
+ Nyckeluppdatering: Integrera MemorySaver och trimma historik for effektivitet. For

```
angsiktigt: PostgreSQL-support. github.com github.com

+ Kodexempel:

y

```
>
python “ Minimera | ~ Packa upp > Kr 2 Kopiera

```
~

```
from langchain_community.vectorstores import FAISS
from langchain_openai import OpenAIEmbeddings

from langchain_core.prompts import ChatPromptTemplate
from config.prompts import MEMORY_PROMPT

```
embeddings = OpenAIEmbeddings()

vectorstore = FAISS.from_texts(["Initial"], embeddings)
llm = ChatOpenAI (model="gpt-4o-mini")

memory_chain = MEMORY_PROMPT | llm

```
def generate_memory_node(state) :
history = "\n".join([m["content"] for m in state["messages"][-5:]])
```
# Trimma
```
summary = memory_chain.invoke({"history": history}) .content
```
vectorstore.add_texts([summary] )
state["memory"] = summary
```
return state

### 5. src/progression.py (Dialogprogression)

```
+ Ansvar: Genererar spekulationstrad med 3+ grenar (scenarier + sannolikheter).

---

# Page 10

![Page 10](assets\dokumentation\page-10.png)



## OCR Table 1

| Nyckeluppdatering: + |   |   |   |   | Anvand |   | Io! tor djupare trad, LangGraph-tutorials. som i |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Kodexempel: + |   |   |   |   |   |   |   |
|   |   |   |   |   |   |   | D = = |
|   | python |   |   |   |   |   | Minimera Packa Kor Kopiera upp |
|   | from | langchain_core.prompts |   |   |   |   | import ChatPromptTemplate |
|   | from | langchain_openai |   |   |   |   | import ChatOpenAI |
|   | from | config.prompts |   |   |   | import | TREE_PROMPT |
|   | llm | ChatOpenAI(model="gpt-40-mini") = |   |   |   |   |   |
|   | tree_chain |   |   | TREE_PROMPT = |   |   | | llm |
|   | def | generate_progression_node(state) |   |   |   |   | : |
|   |   | context |   | = | f"{state['input']} |   | | {state['analysis']} | |
|   |   | tree | = | tree_chain.invoke({"context": |   |   | context}).content ## JSON: |
|   | {'branches': |   |   | [{'scenario': |   |   | 0.7}]} '...', 'prob': |
|   |   | state["progression"] |   |   |   |   | eval(tree) (sakra i prod) # Parsa JSON = |
|   |   | return |   | state |   |   |   |
| 6. | config/prompts.py |   |   |   |   |   |   |
| Ansvar: + |   | Centraliserade |   |   |   | prompts | fér konsistens. |
| Utékat + |   | exempel |   | (lagg | till | ENTITY_PROMPT, | etc.): |
|   |   |   |   |   |   |   | oO Vv y | |
|   | python |   |   |   |   |   | = xX Minimera Packa Kor Kopiera |
|   |   |   |   |   |   |   | upp |
|   | from | langchain_core.prompts |   |   |   |   | import ChatPromptTemplate |
|   | AGENT_PROMPT |   |   | = | ChatPromptTemplate.from_template( |   |   |
|   |   | "Du | ar | en | hjalpsam |   | {context}. Svara agent. Input: Kontext: |
|   | koncist." |   |   |   |   |   |   |
|   | ) |   |   |   |   |   |   |
|   | # |   | (6vriga |   | som | tidigare, | sentiment/tree) plus fér nya |
|   |   | ... |   |   |   |   |   |
| 7. | tests/test_agent.py |   |   |   |   |   | (Ny: Tester) |
| Ansvar: - |   | Enhetstester |   |   | med | pytest | state-uppdateringar. |
+ Nyckeluppdatering: Anvand Io! tor djupare trad, som i LangGraph-tutorials.

+ Kodexempel:
ss aaa)
v =

= »)
python * Minimera ~~ Packa upp D Kor O Kopiera

```
from langchain_core.prompts import ChatPromptTemplate
from langchain_openai import ChatOpenAI
from config.prompts import TREE_PROMPT

```
llm = ChatOpenAI(model="gpt-40-mini")
tree_chain = TREE_PROMPT | llm

```
def generate_progression_node(state) :

context = f"{state['input']} | {state['analysis']} |
{state['memory']}"

tree = tree_chain.invoke({"context": context}).content ## JSON:
{'branches': [{'scenario': '...', 'prob': 0.7}]}

```
state["progression"] = eval(tree) # Parsa JSON (sakra i prod)

```
return state

### 6. config/prompts.py
```
+ Ansvar: Centraliserade prompts fér konsistens.

+ Utékat exempel (lagg till ENTITY_PROMPT, etc.):
y

y

xX = . oO .
python Minimera Packa upp Kor Kopiera

|
Vv

```
from langchain_core.prompts import ChatPromptTemplate

```
AGENT_PROMPT = ChatPromptTemplate.from_template(
```
"Du ar en hjalpsam agent. Input: {input}. Kontext: {context}. Svara

```
koncist."
)
# ... (6vriga som tidigare, plus nya fér sentiment/tree)
XM yy

### 7. tests/test_agent.py (Ny: Tester)

- Ansvar: Enhetstester med pytest for state-uppdateringar.

---

# Page 11

![Page 11](assets\dokumentation\page-11.png)



## OCR Table 1

| Exempel: + |   |   |   |   |   |   |   |
| --- | --- | --- | --- | --- | --- | --- | --- |
|   |   |   |   |   |   |   | D x |
|   | python |   |   |   |   |   | = Packa Minimera Kor Kopiera upp |
|   | import |   | pytest |   |   |   |   |
|   | from | src.agent |   |   | import |   | create_agent_node |
|   | def | test_agent_output(): |   |   |   |   |   |
|   |   | state |   | {"input": = |   |   | "Hej", "analysis": {}, "memory": |
|   |   | result |   | create_agent_node(state) = |   |   |   |
|   |   | assert |   | “output" |   | in | result and len(result["output"]) 0 > |
| Anvandning |   |   |   |   |   |   |   |
| Grundlaggande |   |   |   |   | Exempel |   |   |
|   | python |   | src/main.py |   |   | och | input "Beratta vadret". Agenten analyserar ange som om |
| intention |   | ("query |   | vader"), |   | uppdaterar | pa follow-ups (t.ex. minne och spekulerar "Vill du ha |
| prognos?"). |   |   |   |   |   |   |   |
| Avancerad |   |   | Anvandning |   |   |   |   |
| Multi-Session: + |   |   |   | Anvand |   | thread_id | config for i konversationer. separata |
| Streaming: + |   |   | Lagg | till | stream_mode="values" |   | i realtids-output. app.invoke github.com |
| Streamlit-Integration: + |   |   |   |   |   |   | fér GitHub-exempel React-agent med minne. se |
|   | github.com |   |   |   |   |   |   |
| Exempeloutput |   |   |   | fran | test: |   |   |
|   |   |   |   |   |   |   | x 0 |
|   | text |   |   |   |   |   | Packa Kopiera upp |
+ Exempel:
r

x D

Xa = (a) .
python Minimera Packa upp Kor Kopiera

```
import pytest
from src.agent import create_agent_node

def test_agent_output():

state = {"input": "Hej", "analysis": {}, "memory": "progression":
```
tht
result = create_agent_node(state)
```
assert “output" in result and len(result["output"]) > 0
```
Anvandning

Grundlaggande Exempel

Kor python src/main.py och ange input som "Beratta om vadret". Agenten analyserar
intention ("query vader"), uppdaterar minne och spekulerar pa follow-ups (t.ex. "Vill du ha

prognos?").

Avancerad Anvandning
```
+ Multi-Session: Anvand thread_id i config for separata konversationer.
```
+ Streaming: Lagg till stream_mode="values" i app.invoke fdr realtids-output. github.com

+ Streamlit-Integration: For web-UlI, se GitHub-exempel fér React-agent med minne.

github.com

Exempeloutput fran test:

x »)
text *“ Minimera Packa upp 0 Kopiera

---

# Page 12

![Page 12](assets\dokumentation\page-12.png)



## OCR Table 1

| Anvandarinput: |   |   |   | Vad | ar | LangChain? |   |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Svar: |   | LangChain |   |   | ar ett |   | pa ramverk analys: LLM-appar. Baserat |
| Intention=info_query |   |   |   |   |   | (conf=0.9). | Minne uppdaterat. Méjliga nasta: |
| Férdjupning |   |   | (prob=0.6). |   |   |   |   |
| Best | Practices |   |   |   | (Baserat |   | pa 2025-S6k) |
| Memory: + |   | Anvand |   | checkpoints |   |   | for historik for kostnadseffektivitet. transient trimma state; |
| For | multi-agent: |   |   | Namespace |   |   | agent. per github.com github.com |
| Parallellism: + |   |   | Begransa |   |   | till 3-5 | runnables fér undvika token-6verskridanden. att |
|   | blog.langchain.com |   |   |   |   |   |   |
| Felhantering: + |   |   | Lagg |   | till | retry | chains; med LangSmith. i monitora |
| Ekonomisk + |   |   | Viabilitet: |   | Anvand |   | for benchmarka arkitekturer. |
|   | blog.langchain.com |   |   |   |   |   |   |
| Community-Tips: + |   |   |   | Strukturera |   |   | noder/edges tydligt for debugging. @_gskr_ |
| Extendering |   |   |   |   |   |   |   |
| Fler + | Analysatorer: |   |   |   | Lagg | till | kedjor (t.ex. for spaCy). i NER med RunnableParallel |
| Hierarkiska + |   |   | Agenter: |   | Integrera |   | for fléden. supervisor team-baserade github.com |
| Andra + |   | LLMs: | Byt | ChatOpenAI |   |   | till ChatAnthropic |
|   |   |   |   |   |   |   | . |
| Langsiktigt + |   |   | Minne: |   | Konfigurera |   | fér PostgreSQL-checkpointer cross-session. github.com |
| Simulering: + |   |   | Anvand |   | LangGraph's |   | offline-test evaluation-tools dialoger. av github.com |
| Troubleshooting |   |   |   |   |   |   |   |
| API-Fel: + |   | Kontrollera |   |   | .env | och | fdr kvoter. Anvand kostnad. gpt-4o0-mini |
|   |   |   |   |   |   |   | | |
Anvandarinput: Vad ar LangChain?
```
Svar: LangChain ar ett ramverk for LLM-appar. Baserat pa analys:

```
Intention=info_query (conf=0.9). Minne uppdaterat. Méjliga nasta:
Férdjupning (prob=0.6).

Best Practices (Baserat pa 2025-S6k)

```
+ Memory: Anvand checkpoints for transient state; trimma historik for kostnadseffektivitet.

```
For multi-agent: Namespace per agent. github.com github.com

+ Parallellism: Begransa till 3-5 runnables fér att undvika token-6verskridanden.

blog.langchain.com
```
+ Felhantering: Lagg till retry i chains; monitora med LangSmith.

+ Ekonomisk Viabilitet: Anvand for hogvardesuppgifter; benchmarka arkitekturer.

```
blog.langchain.com

```
+ Community-Tips: Strukturera noder/edges tydligt for debugging. @_gskr_

```
Extendering

```
+ Fler Analysatorer: Lagg till kedjor i RunnableParallel (t.ex. for NER med spaCy).
+ Hierarkiska Agenter: Integrera supervisor for team-baserade fléden. github.com

```
+ Andra LLMs: Byt ChatOpenAI till ChatAnthropic .
+ Langsiktigt Minne: Konfigurera PostgreSQL-checkpointer fér cross-session. github.com

```
+ Simulering: Anvand LangGraph's evaluation-tools for offline-test av dialoger. github.com

```
Troubleshooting

+ API-Fel: Kontrollera .env och kvoter. Anvand gpt-4o0-mini fdr kostnad.

en | SEEN Der nT Se

---

# Page 13

![Page 13](assets\dokumentation\page-13.png)



## OCR Table 1

| MEMOry~LaCkage: * |   |   |   |   | Messages |   | github.com |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Graph-Loops: + |   |   | Lagg | till conditional |   |   | fér edges bryta cykler. att |
| Tom + | Output: |   | Verifiera | prompts |   | for | strukturerad JSON; med testa print(state) |
|   |   |   |   |   |   |   | . |
| 2025-Uppdateringar: + |   |   |   | Uppgradera |   |   | (t.ex. LangGraph features imperative API fér om nya |
| minne). |   | github.com |   |   |   |   |   |
| Referenser |   |   |   |   |   |   |   |
| Officiella + |   | LangGraph |   | Docs: | Multi-Agent |   | Overview. langchain-ai.github.io |
| Tutorials: + |   | Hands-On |   | LangGraph |   | Agents. | datacamp.com |
| GitHub |   | Diskussioner: |   | Memory |   | i Multi-Agent | Har. github.com |
| + |   |   |   |   |   |   |   |
| X-Post: + |   | Community-fragor |   |   | om | LangGraph | Har. @_gskr_ |
| Denna | dokumentation |   |   | ar komplett |   | for | for bidra via GitHub uppdateringar. Lycka till start; |
| med | utvecklingen! |   |   |   |   |   |   |
- MEMOry~LaCkage: IIIa Messages reyelvUruel, dlivalu Trim_messages. github.com
+ Graph-Loops: Lagg till conditional edges fér att bryta cykler.
```
+ Tom Output: Verifiera prompts for strukturerad JSON; testa med print(state) .

```
+ 2025-Uppdateringar: Uppgradera LangGraph om nya features (t.ex. imperative API fér

minne). github.com

Referenser

+ Officiella LangGraph Docs: Multi-Agent Overview. langchain-ai.github.io
+ Tutorials: Hands-On LangGraph Agents. datacamp.com

+ GitHub Diskussioner: Memory i Multi-Agent Har. github.com

+ X-Post: Community-fragor om LangGraph Har. @_gskr_

```
Denna dokumentation ar komplett for start; bidra via GitHub for uppdateringar. Lycka till

```
med utvecklingen!