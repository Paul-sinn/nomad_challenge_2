from agents import Agent, output_guardrail,Runner,RunContextWrapper,GuardrailFunctionOutput

from models import TechOutputGuardRailOutput, AccountOutputGuardRailOutput, OrderOutputGuardRailOutput, BillOutputGuardRailOutput,UserAccountContext


technical_output_guardrail_agent= Agent(
    name="Complaints Output Guardrail",
    instructions="""
    Analyze the complaints agent response and check if it inappropriately contains:
    
    - Menu recommendation content that should be handled by the Menu Agent
    - Order-taking or order-management content that should be handled by the Order Agent
    - Reservation booking or reservation-management content that should be handled by the Reservation Agent
    - Off-topic content unrelated to the restaurant
    
    The complaints agent should focus on guest complaints, apologies, resolution steps, escalation, and complaint intake.
    Return true for any field that contains inappropriate content for a complaints response.
    """,
    output_type=TechOutputGuardRailOutput,
)

@output_guardrail
async def technical_output_guardrail(
    wrapper:RunContextWrapper[UserAccountContext],
    agent:Agent,output:str
):
    result= await Runner.run(technical_output_guardrail_agent,
                             output,
                             context=wrapper.context)
    validation = result.final_output

    triggered = (
        validation.contains_off_topic
        or validation.contains_menu_data
        or validation.contains_order_data
        or validation.contains_reservation_data
    )
    
    return GuardrailFunctionOutput(
        output_info= validation,
        tripwire_triggered= triggered,
    )
