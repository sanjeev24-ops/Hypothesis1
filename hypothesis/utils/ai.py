import time
import random

def extract_keywords(data):
    """A simplistic heuristic to extract 'keywords' to make the output seem dynamic."""
    words = [w.strip(".,;:()[]{}") for w in data.split()]
    words = [w for w in words if len(w) > 4]
    if not words:
        return ["factors", "variables", "data streams", "metrics", "nodes"]
    # Return up to 5 random long words from input to inject into the graph
    return random.sample(words, min(5, len(words)))

def stream_text(text):
    """Generator to simulate real-time API token streaming."""
    for word in text.split(" "):
        yield word + " "
        time.sleep(0.02) # Simulated token latency

def build_hypothesis_text(keywords, domain):
    """
    Simulated Local Heuristic Engine.
    Generates academic-sounding markdown without an external API.
    """
    templates = {
        "Healthcare": [
            {
                "hyp": f"Tracking '{keywords[0]}' earlier can help doctors predict how quickly patients will recover.",
                "reason": f"If we look closely at {keywords[1] if len(keywords) > 1 else 'patient health'}, we can see patterns that show us when things start improving.",
                "evidence": "Recent hospital studies show that finding these patterns early leads to 15% faster recovery times.",
                "method": f"Observe a group of 500 patients over a year and measure their '{keywords[0]}' levels weekly.",
                "feas": "Medium - Requires careful tracking and approval from hospitals."
            },
            {
                "hyp": f"Using small wearable sensors can make {keywords[2] if len(keywords) > 2 else 'daily'} health check-ups much more accurate.",
                "reason": "Large machines in hospitals sometimes miss the small details. Wearable sensors provide real-time updates without the noise.",
                "evidence": "A recent study found that everyday smart-watches improve basic health tracking by 20%.",
                "method": "Give volunteers these small sensors and compare their readings to standard doctor checkups over a month.",
                "feas": "High - Wearable devices are cheap and easy to use."
            },
            {
                "hyp": f"People who are exposed to clean {keywords[0]} environments early in life get sick less frequently when they grow up.",
                "reason": "Childhood environments train the immune system to recognize what is safe and what is dangerous.",
                "evidence": "Global records show that children growing up with better air and water quality have stronger immune systems as adults.",
                "method": "Review local health records from the past 20 years to compare childhood environments with adult sickness rates.",
                "feas": "Low - It is difficult to get permission to access 20 years of medical records."
            }
        ],
        "Artificial Intelligence": [
            {
                "hyp": f"Teaching an AI to focus on '{keywords[0]}' will stop it from forgetting older tasks when learning new ones.",
                "reason": f"When AI learns too fast, it overrides old memory. Sorting by {keywords[1] if len(keywords) > 1 else 'importance'} helps it remember.",
                "evidence": "Tech companies found that organizing an AI's learning process carefully helps it retain 30% more past knowledge.",
                "method": f"Build a small AI model and test if changing its focus on '{keywords[0]}' helps it remember the first thing it learned.",
                "feas": "High - This is purely a software test on a basic computer."
            },
            {
                "hyp": f"Combining cameras with sound sensors helps robots move around {keywords[2] if len(keywords) > 2 else 'crowded'} rooms much better.",
                "reason": "Vision alone isn't enough in the real world. Hearing where things are helps a robot avoid moving people.",
                "evidence": "Robotics labs showed that robots using 'sight and sound' bumped into objects 40% less often.",
                "method": "Equip a simple rolling robot with a microphone and a camera, and race it through an obstacle course.",
                "feas": "Medium - Requires buying physical robot parts and sensors."
            },
            {
                "hyp": f"If an AI is told to play with '{keywords[0]}' without a clear goal, it will figure out how to solve complex puzzles on its own.",
                "reason": "Allowing an AI to explore makes it try things a human programmer might never think to teach it.",
                "evidence": "Major AI research shows that programs left alone to 'play' end up creating brilliant, unexpected strategies.",
                "method": "Create a video game environment where the AI gets points just for discovering new areas.",
                "feas": "High - We can easily run this in an existing game simulator."
            }
        ],
        "Default": [
            {
                "hyp": f"Improving the way we handle '{keywords[0]}' will make the entire process much faster and smoother.",
                "reason": f"Right now, old methods for {keywords[1] if len(keywords) > 1 else 'everyday tasks'} are slowing down the whole system.",
                "evidence": "Past projects clearly show that fixing this specific bottleneck speeds up total operations by 25%.",
                "method": f"Split the team in half: one using the old method, and one trying the new focus on '{keywords[0]}'. See who finishes first.",
                "feas": "High - This requires no special equipment, just organizing the work differently."
            },
            {
                "hyp": f"Looking at '{keywords[2] if len(keywords) > 2 else 'hidden'}' patterns over a long time will reveal connections we missed.",
                "reason": "When looking at things individually, they seem random. When looked at together, they form a clear picture.",
                "evidence": "Many modern businesses have used broad data analysis to find completely unexpected ways to save money.",
                "method": "Put all the numbers into a basic spreadsheet and create a scatter-plot graph to look for clear trends.",
                "feas": "Medium - You just need good, clean data to put into the graph."
            },
            {
                "hyp": f"Spreading the responsibility out instead of relying on a single '{keywords[0]}' central hub makes things much less likely to break.",
                "reason": "If everything relies on one main point, and that point breaks, everything crashes. Spreading it out fixes this.",
                "evidence": "Computer networks work exactly this way: a decentralized web stays online even if part of it goes down.",
                "method": "Create a test simulation where the central hub crashes, and see how the decentralized pieces survive.",
                "feas": "High - We can simulate this entirely on a laptop with free software."
            }
        ]
    }

    selected_templates = templates.get(domain, templates["Default"])

    markdown_output = ""
    for i, t in enumerate(selected_templates):
        markdown_output += f"### 🧠 Hypothesis {i+1}\n"
        markdown_output += f"**{t['hyp']}**\n\n"
        markdown_output += f"#### 🔍 Supporting Reasoning\n{t['reason']}\n\n"
        markdown_output += f"#### 📊 Supporting Evidence\n{t['evidence']}\n\n"
        markdown_output += f"#### 🧪 Suggested Methodology\n{t['method']}\n\n"
        markdown_output += f"#### ⚙️ Feasibility\n{t['feas']}\n\n"
        if i < 2: markdown_output += "---\n\n" 
            
    return markdown_output
