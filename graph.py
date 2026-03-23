from langgraph.graph import StateGraph, START, END

from typing import TypedDict
from agents.supervisor import supervisor_agent
from agents.aggregator import aggregator_agent
from agents.script_maker import script_maker
from agents.image_generator import image_generator
import constants
import json

supervisor = supervisor_agent()
aggregator = aggregator_agent()
image_generator = image_generator()

# worker agents
script_mkr = script_maker()

class AgentState(TypedDict):
    user_input: str
    supervisor_agent: str
    planner_agent: str
    reels_generator: str
    aggregator_agent: str

def supervisor_flow(state: AgentState) -> dict:
    user_input = state["user_input"]
    response = supervisor.supervise(user_input=user_input)
    return {constants.AGENT_STATE_SUPERVISOR_AGENT: response[constants.AGENT_STATE_SUPERVISOR_AGENT]}

def planner_router(state):
    nodes = []
    if "reels_generator" in state[constants.AGENT_STATE_SUPERVISOR_AGENT]:
        nodes.append("reels_generator")
    else:
        nodes.append("aggregator_agent")
    return nodes

def script_maker(state: AgentState) -> dict:
    user_input = state[constants.AGENT_STATE_USER_INPUT]
    response = script_mkr.investment_advice(user_input)
    return {constants.AGENT_STATE_REEL_GENERATOR: response[constants.AGENT_STATE_REEL_GENERATOR]}

def aggregator_flow(state: AgentState) -> dict:
    response = ""
    if "reels_generator" in state[constants.AGENT_STATE_SUPERVISOR_AGENT]:
        response = state[constants.AGENT_STATE_REEL_GENERATOR]
        reel_content = json.loads(response)

        scenes = reel_content["reels_content"]["scene_breakdown"]
        image_generator.create_img(scene_breakdown=scenes)

        script = reel_content["reels_content"]["short_script"]
        image_generator.generate_voice(script)

        # image_generator.generate_srt(script=script, output_file="outputs/subtitles.srt")

        image_data = []
        for i, scene in enumerate(scenes):
            duration = scene["duration"]
            path = f"outputs/scene_{i+1}.png"
            image_data.append({ "path": path, "duration": duration})

        image_generator.create_video(image_data=image_data,
                                    output_file="output.mp4", 
                                    audio_file="outputs/voice.wav",
                                    subtitiles="subtitles.srt")
        
        print("response:", response)
        user_input = state["user_input"]
        result = aggregator.combine(user_input, response)
        response = result[constants.AGENT_STATE_AGGREGATOR_AGENT]
    if len(response) == 0:
        return {constants.AGENT_STATE_AGGREGATOR_AGENT: "Apologies I don't have any information in this topic"}
    return {constants.AGENT_STATE_AGGREGATOR_AGENT: response}

def create_workflow():
    builder = StateGraph(AgentState)

    builder.add_node("supervisor_agent", supervisor_flow)
    builder.add_node("reels_generator", script_maker)
    builder.add_node("aggregator_agent", aggregator_flow)

    builder.add_edge(START, "supervisor_agent")
    builder.add_conditional_edges(
        "supervisor_agent",
        planner_router,
        {
            "reels_generator": "reels_generator",
            "aggregator_agent": "aggregator_agent"
        }
    )
    builder.add_edge("reels_generator", "aggregator_agent")
    builder.add_edge("aggregator_agent", END)

    return builder.compile()

app = create_workflow()

