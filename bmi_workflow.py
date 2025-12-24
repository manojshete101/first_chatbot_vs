from langgraph.graph import StateGraph, START, END
from typing import TypedDict

class BMIState(TypedDict):
    weight_kg: float
    height_m: float
    bmi: float
    category: str

def calculate_bmi(state: BMIState) -> BMIState:

    weight = state['weight_kg']
    height = state['height_m']
    bmi = weight/(height**2)
    state['bmi'] = round(bmi, 2)
    return state

def label_bmi(state: BMIState) -> BMIState:
    bmi = state['bmi']
    if bmi < 18.5:
        state["category"] = "Underweight"
    elif 18.5 <= bmi < 25:
        state["category"] = "Normal"
    elif 25 <= bmi < 30:
        state["category"] = "Overweight"
    else:
        state["category"] = "Obese"
    return state



# define your graph
graph = StateGraph(BMIState)
# add nodes to your graph
graph.add_node('calculate_bmi1', calculate_bmi)
graph.add_node('label_bmi1', label_bmi)

# add edges to your graph
graph.add_edge(START, 'calculate_bmi1')
graph.add_edge('calculate_bmi1', 'label_bmi1')
graph.add_edge('label_bmi1', END)


# compile the graph
workflow = graph.compile()
if __name__=="__main__":
    intial_state = {'weight_kg':70, 'height_m':1.73}
    final_state = workflow.invoke(intial_state)
    print(final_state)

# from IPython.display import Image
# Image(workflow.get_graph().draw_mermaid_png())