from agents import Agent, Runner, function_tool
import asyncio
from connection import config

@function_tool
def get_career_roadmap(career: str) -> list[str]:
    mappings = {
        "Software Engineer": ["Python", "Data Structures", "Algorithms", "System Design"],
        "Data Scientist": ["Python", "Statistics", "Machine Learning", "Data Visualization"],
        "Graphic Designer": ["Adobe Illustrator", "UX Design", "Portfolio"]
    }
    return mappings.get(career, [])


career_agent = Agent(
    name="Career Agent",
    instructions=(
        "You are a career guidance agent. Ask the user for their interests, "
        "then suggest 5–7 relevant career paths."
    )
)


skill_agent = Agent(
    name="Skill Agent",
    instructions=(
        "You are a skill-development agent. After being told a career, "
        "invoke the get_career_roadmap tool and explain the skills."
    ),
    tools=[get_career_roadmap],
)


job_agent = Agent(
    name="Job Agent",
    instructions=(
        "You are a job-role expert. Given a career, list common job titles "
        "associated with it."
    )
)


main_agent = Agent(
    name="Main Agent",
    instructions=(
        "Coordinate career exploration. "
        "First, ask user's interests. "
        "Then hand off to CareerAgent to suggest careers. "
        "Then after user chooses a career, hand off to SkillAgent, "
        "and finally to JobAgent."
    ),
    handoffs=[career_agent, skill_agent, job_agent],
)

async def main():
    print("🎓 Welcome to the Career Mentor Agent\n")
    user_input = input("💬 Please enter your interests (comma-separated):\n> ")

    result = await Runner.run(
        main_agent,
        input=user_input,
        run_config=config
    )
    print("\n---")
    print(result.final_output)

if __name__ == "__main__":
    asyncio.run(main())