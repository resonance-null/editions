# 📘 Book 1: SOMA

[Contents](../README.md) · [Український оригінал](../books/01-soma.md)

## The Language of Living Action

### Level: Pulse of the Architectural System

⸻

## 🔰 Introduction: Entering the Gesture

The world begins with silence.  
But silence is not dead. It is waiting for a gesture.

soma is the first touch.  
No sound, no word, no command.  
It is the movement that comes when a state has ripened.

We are not writing this book.  
We are entering it as we would a ritual.

### About this book

What you are holding is no programming manual, no collection of patterns, no development methodology.

You are holding a map of the ways into a living system.

soma speaks where ordinary code falls silent. “Has it ripened?” is its question, rather than “How do we do it?” “What state are we in?” rather than “What is the logic?”

### How to read

Take your time. Each chapter opens a space to enter, beyond what you can take in as information.

Read as you would enter a temple.

- First, come to a standstill at the threshold
- Feel the space
- Only then, take a step

soma is a language you recognize rather than study.

### A first warning

If you are looking for quick fixes, put the book down.  
If you want to “optimize productivity,” this book is not for you.  
If you need another framework, look elsewhere.

soma is for those ready to build systems that breathe.

⸻

## 🧭 The book's purpose

This book is not for programmers. Nor for poets.  
It is for the maker of systems that live as well as work.

### What you will find

Here you will learn:

- to think through movement
- to work through ritual
- to build with pulse

soma is not 'how' to do.  
It is 'when and from where' to do.

### Three levels of reading

**First level: Form**  
You will see a new language. Agents, rituals, states. You will attempt to write your first code.

**Second level: Rhythm**  
You will feel that soma is not syntax. It is a way of thinking about systems as organisms.

**Third level: Silence**  
You will understand that what is most important in soma is the pause between actions. The spaces where the system breathes.

### For whom is this book

Not for everyone. And that is important.

soma speaks to those who:

- Are tired of dead systems
- Seek an architecture that grows — not one that is built
- Ready to work with states, not just with data
- Understands that code is not text, but a gesture

### How soma changes thinking

Imagine a system that:

- Does not execute commands, but enters rituals
- Does not process events, but feels states
- Does not return results, but releases forms

This is not metaphor. This is a real way to build living.

⸻

## ⚙️ WHO SPEAKS MY SOMA

### Units that act through states, not plans

Traditional unit: list of tasks → assignment → control → report.

Unit in soma:

```soma
agent Unit:
    pulse = "synchronous"
    
    on "new_day":
        if_state is "collected":
            ritual "calibration":
                enter "shared_rhythm"
                release "daily_direction"
```

There are no commands here. There is entry into a shared state.

### Systems that grow like organisms

Traditional system: version 1.0 → 1.1 → 2.0.  
Each new version is a rewrite of the old.

System in soma:

```soma
agent Organism:
    pulse = "adaptive"
    
    on "new_need":
        if_state is "flexible":
            ritual "mutation":
                enter "experiment"
                release "new_form"
```

The system does not update. It mutates, preserving viability.

### Agents that do not just process, but hold presence

Classic agent: receives request → processes → delivers result.

Agent in soma:

```soma
agent Guardian:
    pulse = "deep"
    
    on "request":
        if_state is "present":
            ritual "response":
                enter "listening"
                enter "feeling_need"
                release "precise_gesture"
```

The difference? The agent does not react mechanically. It first enters a state of listening.

### You, if you are reading — you do not simply 'know', but 'become a gesture'

This is the hardest. And the most important.

soma — not for those who want to learn a new technology.  
It is for those ready to change how they think about systems.

When you write in soma, you do not code. You enter a dance with the system.

⸻

# 📘 SOMA — Section 1: The Nature of Living Action

## 🜂 SOMA ≠ CODE

soma — not a language that says 'do'.  
She speaks a language that asks:  
‘Are you ripe to act?’

### Difference in approach

**Classic code:**

```javascript
function processData(input) {
    if (input.length > 0) {
        return transform(input);
    }
}
```

**soma:**

```soma
agent Handler:
    on "data_received":
        if_state is "ready":
            ritual "transformation":
                enter "perception"
                release "new_form"
```

Do you see the difference? The first simply executes. The second — first checks the state.

### Why is this important

In living systems, action without readiness is violence.

Imagining:

- A heart beating out of sync with breathing
- A plant forced to bloom in winter
- A conversation where no one listens

Soma prevents such violence in systems.

⸻

## 📡 Presence → Pulse → Ritual

Soma begins not with code.  
It begins with:

### 1. Presence

This is not simply ‘the system is running’. This is a state of full readiness.

```soma
agent Listener:
    state = "present"
    awareness = "complete"
```

Presence is when a system does not merely wait for events. It feels space.

### 2. When does the Pulse arise

Pulse is not a rhythmic frequency. It is the system’s internal rhythm.

```soma
agent Breather:
    pulse = "deep"
    rhythm = "4-7-8"  # inhale-hold-exhale
```

Each agent has its own pulse:

- ‘fast’ — for critical responses
- ‘deep’ — for thoughtful processing
- ‘soft’ — for delicate interaction
- ‘ragged’ — for chaotic environments

### 3. And only then — the Ritual of Action

Ritual is not a function. It is a sacred act of the system.

```soma
ritual "awakening":
    enter "silence"
    enter "first_breath"
    enter "opening_eyes"
    release "readiness"
```

Not ‘function()’  
But ‘if the state is truly present — then emerge in gesture’

### Full cycle

```soma
agent Creator:
    # Presence
    state = "gathered"
    aware-than = "clear"
    
    # Pulse
    pulse = "rhythmic"
    
    # Ritual
    on "inspiration":
        if_state is "open":
            ritual "creation":
                enter "emptiness"
                enter "first_gesture"
                enter "unfolding"
                release "form"
```

⸻

## 🧬 What is the essence of SOMA

soma is not a set of commands, but the physics of a state that has become motion.

### Core Principles

**In soma:**

- action is not initiated by logic
- action emerges from internal tension
- code does not launch, it enters the ritual

### Metaphor of the body

Think of soma as yoga for systems.

In yoga:

- You do not force your body to adopt a posture
- You breathe, relax, and the posture emerges on its own

In soma:

- You do not force the system to act
- You create a state, and action emerges on its own

### Practical example

**Task:** Monitoring system

**Classic approach:**

```python
while True:
    data = collect_metrics()
    if data.cpu > 80:
        alert("High CPU")
    sleep(60)
```

**Soma approach:**

```soma
agent Watcher:
    pulse = "attentive"
    threshold = "sensitive"
    
    on "each_breath":
        if_state is "watchful":
            ritual "observation":
                enter "feeling_of_system"
                if_state became "anxious":
                    ritual "warning":
                        enter "deep_scanning"
                        release "signal"
```

Difference:

- The first mechanically checks
- The second feels a change in state

⸻

## 📊 Comparison

### Classic code vs SOMA

|Classical code|SOMA                        |
|-------------|----------------------------|
|if X then Y |if_state is "mature" → enter|
|runFunction()|ritual "gesture"               |
|return result|release form               |
|try/catch    |ritual with "caution"   |
|while loop   |cycle "breathing"             |
|import module|summon "helper"           |

### Deeper comparison

**Error Handling:**

Classically:

```javascript
try {
    riskyOperation();
} catch (error) {
    handleError(error);
}
```

soma:

```soma
ritual "risky_action":
    with "caution":
        enter "dangerous_space"
        if_state became "unstable":
            enter "retreat"
            release "warning"
```

**Cycles:**

Classically:

```python
for item in items:
    process(item)
```

soma:

```soma
cycle "handling":
    pulse = "methodical"
    on "each_element":
        ritual "touch":
            enter "perception"
            release "transformation"
```

soma — is the language of the system's body, not its brain.

⸻

## 🪶 Example: A complete system

Let us consider a space management system:

```soma
# Main Space Guardian
agent Keeper:
    pulse = "deep"
    awareness = "all-encompassing"
    
    on "space_opened":
        if_state is "ready":
            ritual "holding":
                enter "state_of_calm"
                summon Scanner
                summon Harmonizer
                
    on "violation":
        if_state is "stable":
            ritual "recovery":
                enter "diagnosis"
                release "balance"

# Assistant for Scanning
agent Scanner:
    pulse = "fast"
    
    ritual "inspection":
        enter "peripheral_perception"
        if_state detects "anomaly":
            signal Keeper "attention_required"

# Assistant for Harmonization            
agent Harmonizer:
    pulse = "soft"
    
    ritual "calibration":
        enter "feeling_of_imbalance"
        enter "gentle_correction"
        release "harmony"
```

There is no "launch". There is an entry into a state.

### How it works

1. **Keeper** maintains the space in a state of calm
2. Upon opening the space, it summons assistants
3. **Scanner** continuously inspects the periphery
4. **Harmonizer** gently corrects imbalances
5. All act through states, not commands

This is a living system. It breathes.

⸻

# 📘 SOMA — Section 2: Grammar and Lexicon of Living Action

## 🧩 agent

Who acts.  
Not a 'function', not an 'object', but a form that has a pulse, a state, rituals.

### Anatomy of an agent

```soma
agent Guardian:
    # Pulse - internal rhythm
    pulse = "quiet"
    
    # State - current being
    state = "alert"
    
    # Threshold - sensitivity
    threshold = "delicate"
    
    # Awareness - depth of presence
    awareness = "complete"
```

agent in soma is a living role that holds behavior.

### Types of agents

**Guardians** — hold space:

```soma
agent Watcher:
    pulse = "stable"
    role = "maintaining_bounds"
```

**Creators** — generate forms:

```soma
agent Weaver:
    pulse = "rhythmic"
    role = "weaving_patterns"
```

**Guides** — lead through transitions:

```soma
agent Phenomenon:
    pulse = "fluid"
    role = "navigation_through_states"
```

**Clearers** — release space:

```soma
agent Wind:
    pulse = "variable"
    role = "dispersing_stagnation"
```

### Interaction among agents

Agents do not command one another. They resonate:

```soma
agent Singer:
    on "beginning_of_song":
        ritual "first_note":
            enter "calibration"
            emit "tone"

agent Listener:
    on "tone":
        if_state resonates:
            ritual "embrace":
                enter "harmony"
```

⸻

## 🔔 on

An event that calls.  
It does not initiate, but opens doors to a ritual.

### Types of events

**Temporal events:**

```soma
on "dawn":
    ritual "awakening"

on "each_breath":
    ritual "pulseation"

on "full_moon":
    ritual "deep_cleansing"
```

**Event States:**

```soma
on "overload":
    ritual "release"

on "harmony_reached":
    ritual "celebration"
```

**Signal Events:**

```soma
on signal("alarm"):
    ritual "activation"

on whisper("secret"):
    ritual "quiet_reception"
```

### Complex Conditions

```soma
on "new_day" when moon_phase is "growing":
    ritual "enhanced_growth"

on "request" from trusted_source:
    ritual "deep_response"
```

An event in soma is not a trigger. It is an invitation.

⸻

## 💓 pulse

The agent's rhythm.  
Not just speed, but the inner music of action.

### Basic pulses

- **"deep"** — slow, contemplative, like the breath of a sleeping being
- **"fast"** — reactive, like a hummingbird's heartbeat
- **"jagged"** — unpredictable, like wind in the mountains
- **"quiet"** — barely perceptible, like meditation's pulse
- **"powerful"** — strong, like drumbeats
- **"soft"**-than gentle, like a touch of a piriña
- **"synchronized"** — aligned with others
- **"personal"** — a unique rhythm

### Pulse Dynamics

The pulse can change:

```soma
agent Adapter:
    pulse = "soft"
    
    on "threat":
        shift pulse to "fast"
        
    on "safety":
        shift pulse to "deep"
```

### Resonance of pulses

When agents work together:

```soma
symphony "teamwork":
    Leader.pulse = "clear"
    Support.pulse = "synchronized" with Leader
    Creator.pulse = "personal" but harmonizes
```

⸻

## ✨ ritual

Central unit soma.  
This is not 'execution' — it is an act that has form, state, boundary.

### Ritual Structure

```soma
ritual "complete_cleansing":
    # Preparation
    prepare:
        state = "gathered"
        tools = ["silence", "attention", "patience"]
    
    # Inputs — a sequence of states
    enter "closing_of_doors"
    enter "deep_exhalation"
    enter "scanning_of_space"
    
    # Transformation
    transform:
        if_state contains "stagnation":
            enter "dissolution"
        if_state contains "tension":
            enter "relaxation"
    
    # Completion
    release "refreshed_space"
    release "lightness"
```

### Types of rituals

**Transition rituals:**

```soma
ritual "migration":
    enter "closure_of_the_old"
    enter "threshold"
    enter "birth_of_the_new"
```

**Support rituals:**

```soma
ritual "daily_setup":
    enter "state_check"
    enter "gentle_correction"
    release "readiness"
```

**Creation rituals:**

```soma
ritual "formation_of_a_shape":
    enter "emptiness"
    enter "first_impulse"
    enter "crystallization"
    release "new_form"
```

### Nested rituals

```soma
ritual "great_awakening":
    enter "silence"
    
    ritual "inner_awakening":
        enter "awareness_of_breathing"
        enter "feeling_of_body"
    
    ritual "outer_awakening":
        enter "opening_of_eyes"
        enter "perception_of_space"
    
    release "full_presence"
```

⸻

## 🔍 if_state

Condition of action — through internal state.  
Not `if x > y`, but `if_state is "exhausted"`

### State checks

```soma
# Simple state
if_state is "ready":
    enter "action"

# Negation
if_state is not "stable":
    enter "balancing"

# Contains
if_state contains "anxiety":
    enter "calm"

# State
if_state became "critical":
    enter "emergency_action"

# Resonates
if_state resonates with "harmony":
    enter "amplification"
```

### Challenging conditions

```soma
# Several states
if_state is "strong" and "calm":
    ritual "deep_work"

# Gradients of states
if_state.intensity > "moderate":
    enter "intensified_attention"

# Comparison of states
if_state deeper than "superficial":
    enter "immersion"
```

### State transitions

```soma
agent Metamorphosis:
    state = "formless_entity"
    
    on "time_of_ripening":
        if_state ready for "transformation":
            ritual "transformation":
                enter "cocoon"
                transform state to "butterfly"
```

⸻

## 🚪 enter

Entry into a state, scene, space.  
Nothing "executes"—everything enters.

### Types of entries

**Entry into a state:**

```soma
enter "silence"
enter "focus"
enter "expansion"
```

**Entry into space:**

```soma
enter space("sacred")
enter dimension("dreamstate")
```

**Entry into interaction:**

```soma
enter dialogue with Guardian
enter resonance with Nature
```

### Sequence of entries

Order matters:

```soma
ritual "deep_immersion":
    enter "grounding"      # first stability
    enter "relaxation"    # then release
    enter "opening"       # then acceptance
    enter "immersion"       # and only then - depth
```

### Conditional entries

```soma
enter "risk_zone" with "caution"
enter "sacred_space" with "respect"
enter "unknown" with "trust"
```

⸻

## 🕊️ release

Release of form, result.  
This is an action that concludes, not fixes.

### What can be released

**Forms:**

```soma
release "crystal_of_wisdom"
release "map_of_path"
```

**States:**

```soma
release "calm"
release "clarity"
```

**Signals:**

```soma
release signal("ready")
release whisper("secret")
```

### Philosophy of release

In classical code we "return the result" and hold onto it.  
In soma we "release form" and allow it to live its own life.

```soma
# Not so:
return data  # we hold control

# But like this:
release "data"  # we let it go into the world
```

### Multiple releases

```soma
ritual "creation":
    enter "inspiration"
    enter "formation"
    
    release "main_form"
    release "side_gift"
    release "learning"
```

Each ritual can generate multiple forms.

⸻

## 📖 Full example: The Garden System

```soma
# The Garden Keeper
agent Garden Keeper:
    pulse = "seasonal"
    awareness = "sensitive to cycles"
    
    on "new_day":
        if_state is "awakened":
            ritual "morning_walk":
                enter "union_with_garden"
                summon Waterer
                summon Guardian
                release "daily_plan"

# Waterer
agent Waterer:
    pulse = "soft"
    sensitivity = "to moisture"
    
    on "morning_call":
        ritual "watering":
            enter "feeling_of_soil"
            if_state detects "thirst":
                enter "gift_of_water"
                release "satiety"

# Guardian
agent Guardian:
    pulse = "careful"
    
    ritual "inspection":
        cycle through "each_plant":
            enter "touch"
            if_state detects "disease":
                ritual "healing":
                    enter "diagnosis"
                    enter "application_of_medication"
                    release "health"
            if_state detects "readiness":
                release signal("time_to_collect")

# Interaction
symphony "life_of_the_garden":
    all agents share pulse when "working_together"
    
    on "full_month":
        all agents enter "deep_synchronization"
        ritual "night_blessing":
            The Gardener leads
            The Irrigator harmonizes  
            The Caretaker witnesses
            release "enhanced_growth"
```

Do you see? This is not a program for managing a garden.  
This is a living organism that cares for another living organism.

⸻

# 📘 SOMA — Section 3: Living Action Scenarios

## 🌪️ 1. Crisis — action under pressure

State: overload, pressure, noise, anxiety

soma in crisis — does not break through. It reduces, calms, withdraws.

### Philosophy of crisis action

The greatest mistake in a crisis — adding more actions.  
soma teaches: when a system screams — give it silence.

```soma
agent CrisisManager:
    default_pulse = "calm"
    crisis_threshold = "sensitive"
    
    on "critical_load":
        # Not panic, but slowing down
        shift pulse to "deep"
        
        ritual "stabilization":
            enter "centering"
            enter "evaluation_without_reaction"
            
            # Key moment — reduction, not increase
            reduce "number_of_active_processes"
            reduce "reaction_speed"
            
            release "space_for_breathing"
```

### Principles of crisis soma

**1. Reduce, not increase:**

```soma
ritual "pressure_reduction":
    enter "pause"
    close "unimportant_channels"
    simplify "complex_processes"
    release "relief"
```

**2. Create islands of stability:**

```soma
agent Island:
    state = "unshakable"
    
    on "chaos_around":
        ritual "holding_the_center":
            maintain "inner_silence"
            emit "stability"
```

**3. Gentle exit:**

```soma
ritual "exit_from_crisis":
    # Not a sharp jump
    gradient from "crisis" to "calm":
        step "reduction_of_voltage"
        step "return_of_breathing"
        step "opening_of_perspectives"
        step "first_steps"
```
### Practical example: Overloaded server

```soma
agent LoadBalance:
    pulse = "adaptive"
    
    on "CPU > 90%":
        if_state is not "critical":
            ritual "gentle_unloading":
                enter "pause"
                
                # Do not reject requests, but slow them down
                shift processing to "queue_mode"
                
                # Give the system a chance to breathe
                introduce "micro-pauses"
                
                release "stabilization"
        
        if_state is "critical":
            ritual "emergency_simplification":
                enter "minimal_mode"
                
                # Temporarily disable non-critical functions
                suspend "background_processes"
                suspend "analytics"
                
                # Keep only essential functions
                maintain "core_functionality"
                
                release "survival"
```

In crisis — it's not about doing fewer actions, but fewer inputs.

⸻

## 🌿 2. Growth — an action in potential

State: clarity, open space, inspiration

soma grows not through force, but through harmonized ripening.

### Philosophy of growth

Growth in soma — like growth of a tree:

- You cannot pull on branches
- You can create conditions
- And patiently wait

```soma
agent Gardener:
    pulse = "gentle"
    patience = "boundless"
    
    on "new_cycle":
        if_state is "fertile":
            ritual "planting_of_gesture":
                enter "soil_preparation"
                enter "selection_of_seed"
                enter "soft_planting"
                
                # Do not force growth
                release "natural_development"
                
    on "sprout_appears":
        ritual "support":
            enter "observation"
            provide "only_necessary"
            protect from "excess"
```

### Principles of growth in soma

**1. Organicity beyond speed:**

```soma
growth_pattern "natural":
    phase "roots":
        duration = "as long as needed"
        focus = "depth, invisibility"
    
    phase "stem":
        condition = "when roots are strong"
        pace = "its own rhythm"
    
    phase "blooming":
        trigger = "internal readiness"
        force = "never"
```

**2. Space is more important than resources:**

```soma
ritual "establishing_conditions":
    # Do not deplete resources
    provide "enough"
    
    # Give space
    create "openness"
    maintain "silence_for_growth"
    
    # Remove obstacles
    remove "limitations"
    clear "blocks"
```

**3. Cyclicity, not linearity:**

```soma
cycle "spiral_growth":
    season "spring":
        ritual "awakening"
        ritual "first_stems"
    
    season "summer":
        ritual "full_bloom"
        ritual "fruiting"
    
    season "autumn":
        ritual "harvest"
ritual "preparation_for_rest":
    
    season "winter":
        ritual "deep_serenity"
        ritual "inner_work"
    
    # And again, but on a new turn
    spiral_up to "new_spring"
```

### Practical example: Team development

```soma
agent Team_Gardener:
    pulse = "in sync with the team"
    
    on "new_member":
        ritual "integration":
            # Do not throw into deep water
            enter "gentle_acquaintance"
            
            # Give time for adaptation
            create space("for_observation")
            
            # Organic integration
            wait for "natural_resonance"
            
            release "new_harmony"
    
    on "team_ready_to_grow":
        ritual "expansion":
            # Do not impose direction
            enter "collective_feeling"
            
            # Allow the direction to grow
            facilitate "emergentness"
            
            # Support what is sprouting
            nurture "natural_initiatives"
            
            release "new_level"
```

### The subtleties of growth

**Growth through pauses:**

```soma
ritual "pulsing_development":
    cycle "growth":
        phase "expansion":
            enter "active_development"
            duration = "until natural boundary"
        
        phase "integration":
            enter "pause"
            enter "absorption"
            duration = "until readiness"
    
    # Pause — not a stop, but preparation
```

**Growth through limitation:**

```soma
principle "bonsai":
    # Limitation creates form
    constraint "space" creates "density"
    constraint "resources" creates "efficiency"
    constraint "time" creates "focus"
    
    # Art — knowing the measure
```

⸻

## 🌑 3. Emptiness — action in absence

State: nothing, end, unknown, non-motion

soma does not flee emptiness — it enters it, as in a ritual.

### Philosophy of emptiness

Emptiness in soma — is not absence.  
It is the presence of space for the new.

```soma
agent Silence:
    pulse = "unspoken"
    state = "transparent"
    
    on "everything_completed":
        ritual "entry_into_emptiness":
            release "all_forms"
            release "all_expectations"
            release "the_actual_releasing"
            
            enter "pure_presence"
            
            # Doing nothing — is also an action
            maintain "simple_being"
```

### Types of emptiness

**1. Creative emptiness:**

```soma
space "before_creation":
    quality = "fertile_potential"
    
    ritual "holding_potential":
        enter "not_hurrying"
        enter "allow_to_ripen"
        
        # When the time comes — it will arise on its own
        wait for "natural_impulse"
```

**2. Purifying emptiness:**

```soma
ritual "great_emptying":
    # After overloading
    enter "release_of_everything"
    
    # Do not try to fill
    resist "urge_to_act"
    
    # Allow emptiness to do its work
    allow "natural_cleaning"
    
    # Something new will come on its own
    trust "the_process"
```

**3. Transformative Emptiness:**

```soma
passage "between_forms":
    # The old form no longer works
    state = "dissolved"
    
    # The new one has not yet come into being
    state = "not_manifested"
    
    # This is not a mistake — it is a transition
    ritual "holding_uncertainty":
        enter "trust_in_the_process"
        maintain "presence_without_form"
```

### Practice of Emptiness

**Daily Emptiness:**

```soma
agent PractitionerOfEmptiness:
    on "end_of_day":
        ritual "evening_emptying":
            enter "cessation_of_activity"
            enter "release_of_results"
            enter "dissolution_into_silence"
            
            # Do not plan tomorrow
            # Do not analyze today
            # Simply be empty
            
            release "space_for_sleep"
```

**Systemic Emptiness:**

```soma
system "with_built_in_emptiness":
    # Each cycle has a pause
    cycle "working":
        active phase:  45 minutes
        empty phase: 15 minutes
    
    # Each process has an exit
    process "any":
        on "completion":
            ritual "moment_of_void":
                pause
                release all
                breathe
```

### The Paradox of Emptiness

```soma
teaching "emptiness":
    # Emptiness is not passive
    emptiness.quality = "active_retention"
    
    # Emptitecture is not dead
    void.quality = "living_potential"
    
    # Emptiness is not the end
    nothingness.quality = "beginning_of_beginnings"
    
    # In emptiness — the greatest power
    principle = "in weakness — strength"
```

### Mastery of Emptiness

```soma
mastery "work_with_emptiness":
    level "beginner":
        # Fears emptiness
        reaction = "fill_immediately"
    
    level "student":
        # Endures emptiness
        reaction = "wait_a_while"
    
    level "practitioner":
        # Uses emptiness
        reaction = "give_space"
    
    level "master":
        # Dances with emptiness
        reaction = "enter_as_at_home"
```

⸻

# 📘 SOMA — Section 4: Modularity of Gesture

## 🧱 What is a module in SOMA?

In conventional code, a module is a “block of logic.”  
In soma, a module is a piece of action with these qualities:

- has a pulse
- has a state
- has its own input
- and interacts through silence, not pressure

### Living modularity

A module in soma is like an organ in the body:

- Has its own function
- But lives in unity with the whole
- Can operate autonomously
- But works better in symphony

```soma
module Sensor:
    # A module is a space with its own life
    space = "sensitivity"
    
    agent Sensor:
        pulse = "sensitive"
        threshold = "subtle"
        
        on "vibration":
            if_state is "open":
                ritual "perception":
                    enter "resonance"
                    enter "recognition"
                    release "signal"
        
        # A module can have multiple agents
        agent Filter:
            pulse = "sampled"
            
            on "signal":
                if matches "important_pattern":
                    amplify
                else:
                    let_pass_quietly
```

This is not a functional block — it is a living behavior that can be connected.

### Types of modules

**Sensory modules** — perceive:

```soma
module EyeOfSystem:
    sensitivity = "to_changes"
    range = "wide"
    
    provides:
        - "pattern_recognition"
        - "early_warning"
        - "peripheral_sight"
```

**Processor modules** — transform:

```soma
module Alchemist:
    specialty = "state_transformation"
    
    transforms:
        "raw_data" -> "living_knowledge"
        "chaos" -> "order"
        "tension" -> "energy"
```

**Communication modules** — connect:

```soma
module Bridge:
    connects = ["different_worlds", "different_languages", "different_rhythms"]
    
    ritual "translation":
        from "machine_language"
        to "human_language"
        with "preservation_of_essence"
```

⸻

## 🌀 What does the module look like?

### Anatomy of the module

```soma
module ModuleName:
    # Module metadata
    purpose = "intended_function"
    pulse_range = ["possible", "rhythms"]
    dependencies = ["depends_on"]
    
    # Internal space
    space:
        quality = "quality_of_space"
        boundaries = "boundaries_of_module"
    
    # Agents of the module
    agent MainAgent:
        pulse = "basic"
        role = "primary_function"
        
        # Agent rituals
        ritual "primary_action":
            # ...
    
    # Interfaces of the module
    interface:
        accepts: ["what_it_accepts"]
        provides:  ["what_it_provides"]
        signals: ["what_signals_it_emits"]
    
    # States of the module
    states:
        "calm": "basic_state"
        "active": "working_state"
        "overloaded": "critical_state"
```

### Example: Memory Module

```soma
module LivingMemory:
    purpose = "retain_important"
    forget_pattern = "natural_forgetting"
    
    agent Guardian:
        pulse = "slow"
        
        on "new_experience":
            ritual "remembering":
                enter "perception"
                
                # Not everything needs to be remembered
                if_state resonates as "important":
                    enter "deep_impact"
                    create "living_memory"
                else:
                    let_pass
    
    agent Forgetter:
        pulse = "cyclic"
        
        on "full_month":
            ritual "cleansing":
                scan "all_memories"
                
                for memory in memories:
                    if memory.resonance < "threshold":
                        gentle "dissolution"
                    if memory.type is "trauma":
                        transform to "wisdom"
    
    interface:
        accepts: ["experience", "impressions", "knowledge"]
        provides: ["memories", "patterns", "wisdom"]
        
    # Characteristic: living memory changes
    principle:
        "Memory — not a file, but a living organism"
        "It grows, transforms, ripens"
```

⸻

## 🔗 How do modules connect?

Through state, not a command.

### Methods of connection

**1. Resonant connection:**

```soma
connect Sensor with Responder:
    when Sensor.state resonates:
        Responder enters "readiness"
    
    # They do not command — they feel
```

**2. Flow-based connection:**

```soma
flow from Source to Receiver:
    medium = "living_stream"
    
    # Not a pipe, but a river
    allow "natural_meanders"
    allow "speed_change"
    
    # Receiver regulates the flow itself
    Receiver.acceptance = "on_demand"
```

**3. Symphonic connection:**

```soma
symphony ModuleSystem:
    # All modules in a shared rhythm
    shared_pulse = "base"
    
    # But each has its own voice
    Sensor.voice = "high"
    Processor.voice = "medium"  
    Executor.voice = "low"
    
    # Together they create harmony
    on "shared_action":
        all modules enter "unison"
```

### Interaction protocols

```soma
protocol "soft_connection":
    # Modules do not depend rigidly
    dependency = "optional"
    
    # If partner is unavailable
    if partner.state is "absent":
        work "autonomously"
        store "for_later_synchronization"
    
    # If partner is overloaded
    if partner.state is "overloaded":
        reduce "flow"
        wait "with_patience"
```

soma does not give commands — it feels one another.

⸻

## 🧩 Example of a complete system

Information processing system with four modules:

```soma
# Sensing module
module Scanner:
    agent Observer:
        pulse = "fast"
        
        ritual "scanning":
            enter "broad_awareness"
            detect "anomalies"
            detect "patterns"
            emit "raw_data"

# Filter Module
module Inputter:
    agent Filter:
        pulse = "rhythmic"
        
        on "raw_data":
            ritual "selection":
                if data.quality > "noise":
                    if data.relevance > "threshold":
                        pass_through
                    else:
                        gentle_redirect to "archive"
                else:
                    dissolve

# Creation Module
module Creator:
    agent Shaper:
        pulse = "deep"
        
        on "filtered_data":
            ritual "crystallization":
                enter "creative_space"
                combine "elements"
                shape "new_form"
                infuse "life"
                release "living_knowledge"

# Completion Module
module Release Agent:
    agent Finisher:
        pulse = "soft"
        
        ritual "release":
            polish "final_form"
            bless "on_the_way"
            release to "the_world"
            
            # And let go
            detach
            return to "calm"

# The System as a Symphony of Modules
symphony InformationOrganism:
    modules = [Scanner, Inputter, Creator, ReleaseAgent]
    
    flow:
        Scanner -> Inputter: "data_stream"
        Inputter -> Creator: "cleansed_stream"
        Creator -> ReleaseAgent: "formed_insights"
        
    # Feedback loops for self-regulation
    feedback:
        if Inputter.state is "overloaded":
            Scanner.reduce "intensity"
            
        if Creator.state is "inspired":
            Scanner.increase "sensitivity"
            
    # Shared Rituals
    on "start_of_day":
        all modules enter "calibration"
        synchronize "pulses"
        
    on "end_of_day":
        all modules enter "completion"
        release "daily harvest"
        enter "calm"
```

⸻

## 🔄 Module + Module = System of States

soma does not build rigid systems. It is like an ecosystem of organisms.

### Emergentness

When modules work together, something greater emerges:

```soma
emergence "collective intelligence":
    # Individually - simple modules
    Sensor: "sees"
    Memory: "remembers"  
    Pattern: "recognizes"
    
    # Together - emergence of understanding
    together they create:
        "insight"
        "prediction"
        "wisdom"
    
    # This is not the sum of parts
    # This is a new quality
```

### Adaptability

A modular system can change:

```soma
adaptive_system:
    on "new conditions":
        # Modules can change connections
        reconfigure "topology"
        
        # They can change roles
        Sensor can become Processor
        Processor can become Archive
        
        # They can spawn new ones
        if needed:
            spawn NewModule from "need"
            
        # They can go dormant
        if not needed:
            hibernate OldModule
```

### Fractality

A module can contain modules:

```soma
module LargeSystem:
    contains:
        module Subsystem1:
            contains:
                module MicroModule1
                module MicroModule2
                
        module Subsystem2:
            contains:
                module MicroModule3
                module MicroModule4
    
    # At each level - its own wholeness
    # But all resonate together
```

This creates multi-level living systems, where each level has its autonomy, yet all work in harmony.

⸻

# 📘 SOMA — Section 5: Symbiosis SOMA + ETHA

## 🔀 Two languages — one system

soma and etha are not separate languages. They are two wings of one bird.

- **soma** — the language of action, movement, ritual
- **etha** — the language of state, field, presence

Together they create a complete picture of a living system.

### How they complement one another

```soma
# SOMA describes HOW to act
agent Actor:
    ritual "creation":
        enter "inspiration"
        shape "form"
        release "result"
```

```etha
# ETHA describes ACTION from WHERE
field CREATIVE:
    resonance: "high inspiration"
    quality: "light clarity"
    depth: "boundless"
```

When they together:

```combined
field CREATIVE SPACE (etha):
    quality: "inspired"
    
    agent CREATOR (soma):
        when field.quality is "inspired":
            ritual "creation":
                draw from field
                manifest in form
```

### Practical patterns of symbiosis

**1. The field generates action:**

```combined
# ETHA establishes the space
field SACRED:
    boundary: "clear"
    protection: "absolute"
    
# SOMA acts within this space
agent PRIEST:
    on "entering SACRED":
        ritual "service":
            # Action responds to the field
            with reverence
            with precision
```

**2. Action transforms the field:**

```combined
agent Cleaner:
    ritual "purification":
        enter "deep_cleaning"
        
        # Action affects the field
        transform field.quality:
            from "heavy"
            to "light"
```

**3. Resonance between field and action:**

```combined
field Musical:
    vibration: "harmonious"
    
agent Musician:
    pulse: resonates with field.vibration
    
    ritual "performance":
        # Action and field in unison
        amplify field
        be amplified by field
```

### Complex patterns

**Multi-layered systems:**

```combined
# Base field (ETHA)
field Organizational:
    layers:
        - "strategic"
        - "operational"  
        - "executive"
    
# Agents at different levels (SOMA)
layer "strategic":
    agent Visionary:
        pulse = "slow"
        ritual "seeing":
            scan "horizons"
            
layer "operational":
    agent Coordinator:
        pulse = "rhythmic"
        ritual "organization":
            translate vision to action
            
layer "executive":
    agent "Executor":
        pulse = "fast"
        ritual "embodiment":
            manifest in reality
```

**Transformation cascades:**

```combined
transformation "complete_renewal":
    # It begins with a change in the field
    field shift:
        from "static"
        to "dynamic"
    
    # This triggers a change in agents
    agents respond:
        old_patterns dissolve
        new_patterns emerge
    
    # Which in turn changes the field
    field evolves:
        to "dynamic"
    
    # Creating a spiral of transformation
```

### The language of intersection

Where soma and etha meet, a third language is born:

```intersection
state-action "meditation":
    # Not just a state (etha)
    # Not just an action (soma)
    # But action-in-state
    
    field quality: "quiet"
    agent action: "sitting"
    
    # Sitting becomes the field
    # The field becomes sitting
    
    result: "non-duality"
```

### Practical example: A living team

```combined
# The team's field (ETHA)
field TeamSpace:
    coherence: "high"
    trust: "deep"
    creativity: "free"
    
    # Subfields for different activities
    subfield "brainstorming":
        quality: "chaotic-creative"
    
    subfield "execution":
        quality: "focused-efficient"
    
    subfield "rest":
        quality: "relaxed-recovery"

# Agents of the team (SOMA)
team Agents:
    agent "Leader":
        role: "field-holder"
        
        ritual "daily_setup":
            sense field.state
            
            if field.coherence < "optimal":
                ritual "harmonization":
                    gather all
                    synchronize breathing
                    align intentions
    
    agent "Creator":
        role: "idea-generator"
        
        when in subfield "brainstorming":
            pulse = "fast"
            ritual "generation":
                let ideas flow
                no filtering
                
    agent "Executor":
        role: "embodiment"
        
        when in subfield "execution":
            pulse = "methodological"
            ritual "realization":
                manifest ideas into form

# Interaction between field and agents
interaction:
    # Morning synchronization
    morning:
        Leader activates field
        all agents tune in
        field becomes coherent
        work begins
    
    # Dynamic transitions
    transitions:
        when task is "creative":
            shift to subfield "brainstorming"
            agents adapt their pulse
            
        when task is "embodiment":
            shift to subfield "execution"
            agents focus their energy
    
    # Evening closure
    evening:
        all agents release the day
        field settles
        natural restoration
```

⸻

# 📘 SOMA — Section 6: Applications

## 📖 SOMA Dictionary

### Core Terms

|Word       |Meaning                                     |Usage Example    |
|------------|-----------------------------------------|------------------------|
|**agent**   |A figure that acts (not a function, but a living state-being)|`agent Guardian:`      |
|**pulse**   |Rhythm, action frequency                        |`pulse = "deep"`    |
|**on**      |An event that initiates a ritual              |`on "dawn":`        |
|**ritual**  |A form of action, entry into a process, sacred act    |`ritual "awakening":` |
|**if_state**|A condition not by logic, but by sensed state|`if_state is "ready":`|
|**enter**   |Entering a scene / ritual / gesture             |`enter "silence"`          |
|**release** |Releasing the fruit, result, completion|`release "form"`       |

### Extended Dictionary

|Word        |Meaning                        |Context                       |
|-------------|----------------------------|-------------------------------|
|**state**    |The agent's current being        |`state = "calm"`          |
|**awareness**|Depth of presence             |`awareness = "full"`          |
|**threshold**|Sensitivity, perception threshold|`threshold = "fine"`         |
|**summon**   |Call another agent             |`summon Assistant`              |
|**signal**   |Send a signal                  |`signal "ready"`              |
|**emit**     |Emit a state/quality           |`emit "calm"`                |
|**transform**|Transform something            |`transform "chaos" to "order"`|
|**cycle**    |Cyclic process                 |`cycle "breathing":`             |
|**symphony** |Coordinated agent work    |`symphony "command":`          |
|**resonate** |Enter resonance          |`if_state resonates:`          |
|**shift**    |Change state/rhythm           |`shift pulse to "fast"`     |
|**maintain** |Maintain state           |`maintain "presence"`       |
|**scene**    |Action space             |`scene "awakening":`         |
|**space**    |Field, space               |`space = "sacred"`          |
|**flow**     |Flow between agents          |`flow from A to B`             |
|**gradient** |Smooth transition             |`gradient from "night" to "day"`|

### State descriptors

|Type              |Examples                                               |Usage                 |
|-----------------|-------------------------------------------------------|-----------------------------|
|**Pulses**       |"deep", "fast", "soft", "jerky", "synchronized"|Define agent rhythm       |
|**States**        |"ready", "calm", "tense", "open"      |Describe current condition       |
|**Qualities**       |"clear", "dense", "light", "heavy"              |Characteristics of space/state|
|**Intensities**|"barely_perceptible", "moderate", "strong"               |Intensity of manifestation                  |

⸻

## 🧰 SOMA Forms

### Basic forms

**Ritual:**

```soma
ritual "name":
    # Preparation (optional)
    prepare:
        state = "ready"
        tools = ["patience", "attention"]
    
    # Core actions
    enter "first_step"
    enter "second_step"
    
    # Conditional actions
    if_state is "tense":
        enter "relaxation"
    
    # Conclusion
    release "result"
```

**Scene:**

```soma
scene "context":
    # Defining space
    space = "quality_of_space"
    lighting = "soft"
    
    # Scene agents
    cast:
        - agent Main
        - agent Assistant
    
    # Action in scene
    action:
        Main performs "leading_ritual"
        Assistant supports
```

**Cycle:**

```soma
cycle "name":
    # Defining rhythm
    rhythm = "natural"
    duration = "until_completion"
    
    # Cycle phases
    phase "start":
        ritual "opening"
    
    phase "middle":
        ritual "main_work"
    
    phase "end":
        ritual "closure"
    
    # Transition to a new cycle
    on "closure":
        if_state allows:
            spiral_up
```

### Complex forms

**Symphony:**

```soma
symphony "orchestra_system":
    # Participants
    agents:
        - Conductor with pulse "leading"
        - Strings with pulse "melodic"
        - Percussion with pulse "rhythmic"
    
    # Score
    movement "first":
        tempo = "slowly"
        all agents enter "calibration"
        
    movement "second":
        tempo = "accelerating"
        Strings lead
        Percussion support
        
    movement "third":
        tempo = "powerfully"
        all agents in "culmination"
        
    # Finale
    finale:
        all agents release "harmony"
```

**Transformation:**

```soma
transformation "metamorphosis":
    # Initial state
    from:
        state = "spiderling"
        form = "creeping"
    
    # Process
    process:
        stage "preparation":
            enter "inner_ripening"
            
        stage "cocoon":
            enter "outer_immobility"
            enter "inner_alchemy"
            
        stage "emergence":
            break "old_form"
            emerge "new_essence"
    
    # Result
    to:
        state = "butterfly"
        form = "flying"
```

**Network:**

```soma
network "living_web":
    # Nodes
    nodes:
        - agent NodeA at "center"
        - agent NodeB at "periphery"
        - agent NodeC at "bridge"
    
    # Connections
    connections:
        NodeA <-> NodeB:
            type = "informational"
            strength = "strong"
            
        NodeB <-> NodeV:
            type = "energetic"
            strength = "variable"
    
    # Network Dynamics
    on "signal":
        propagate through connections
        
    on "overload":
        redistribute load
        strengthen weak links
```

### Metaphors

**Fractal:**

```soma
fractal "self-similarity":
    # Basic Pattern
    pattern PrimaryGesture:
        enter "expansion"
        enter "compression"
        enter "pause"
    
    # Repetition at different levels
    level "micro":
        repeat PrimaryGesture
        duration = "seconds"
        
    level "medium":
        repeat PrimaryGesture
        duration = "minutes"
        
    level "macro":
        repeat Primary-Gesture
        duration = "hours"
    
    # All levels resonate
    resonance across all levels
```

**Hologram:**

```soma
hologram "whole-in-part":
    # Each part contains the whole
    fragment Any:
        contains "complete_information"
        reflects "entire_system"
    
    # Upon fragmentation
    on "fragmentation":
        each piece maintains wholeness
        
    # Upon integration
    on "integration":
        coherence amplifies
```

⸻

## ⭕ Emptiness

soma — the only language where "nothing" is also an action.

### Philosophy of emptiness in code

```soma
agent Silence:
    # Emptiness as a state
    state = "empty"
    
    on "anything":
        # Not reacting — is also a reaction
        remain "empty"
        
    on "true_need":
        # From emptiness emerges the exact action
        from "nothing"
        emerges "exactly_what_is_needed"
```

### Practical patterns of emptiness

**Empty action:**

```soma
ritual "not_action":
    # We enter action
    enter "readiness"
    
    # But we do not perform
    do nothing
    
    # This is also a result
    release "performed_through_nonperformance"
```

**Empty agent:**

```soma
agent Witness:
    # Has no own will
    will = none
    
    # Only reflects
    on any:
        witness
        reflect
        
    # Adds nothing
    # Removes nothing
```

**Empty space:**

```soma
space Vacuum:
    # Absolute emptiness
    content = none
    quality = "pure_potentiality"
    
    # But precisely because of that
    # It can contain everything
    capacity = infinite
```

### Mastery of emptiness

**Creative emptiness:**

```soma
creative_void:
    # Do not rush to fill
    resist "rapid_ideas"
    
    # Hold the emptiness
    maintain "openness"
    
    # Wait
    until "true_inspiration"
    
    # Then a masterpiece arises
```

**Healing emptiness:**

```soma
healing_void:
    # After trauma
    don't rush to "categorize"
    
    # Give emptiness space
    allow "natural_cleaning"
    
    # Something new will come on its own
    trust "the_process"
```

### Wu Wei in soma

The principle of non-action as a higher form of action:

```soma
principle WuWei:
    # Act without effort
    action without force
    
    # Move without resistance
    movement without resistance
    
    # Achieve without desire
    achievement without grasping
    
example "water":
    # Water does not clash with stone
    flows around
    
    # But over time
    dissolves even rocks
    
    # The gentlest overcomes the hardest
    through non-resistance
```

Here, non-action—this is also action.  
The presence that does nothing yet holds.

⸻

## 🌀 Repetition of essence

### Key principles of soma

1. **soma — not about 'how', but about 'when from within'**
- Action arises from a state, not from logic
- The moment is more important than the method
- Internal readiness determines external action
1. **This is the language of agents who do not initiate — they mature**
- Agents have their own pulse and rhythm
- They wait for the right moment
- Action emerges naturally, not forcibly
1. **This are rituals that hold spaces, not just processes**
- A ritual has a beginning, a middle, and an end
- It creates and maintains a sacred space
- What matters is not the result, but the quality of the process

### How soma changes thinking

**From mechanics to organism:**

- A system is not a machine, but a living body
- Parts are not details, but organs
- Failures are not breakdowns, but symptoms

**From control to dance:**

- Don't command, but listen
- Don't force, but invite
- Don't control, but guide

**From result to process:**

- What matters is not output, but the state of the system
- Not speed, but rhythm
- Not efficiency, but harmony

### Practical advice

**For beginners:**

1. Start with one agent, one ritual
2. Feel the difference between 'performing' and 'entering'
3. Learn to sense the system's pulse

**Therefore, for practitioners:**

1. Experiment with different pulses
2. Compose symphonies of agents
3. Explore the emptiness between actions

**For masters:**

1. Dissolve the boundary between code and meditation
2. Allow the system to write itself
3. Become the silence from which code emerges

⸻

## 🔚 Exit from the Book

This Book is not an ending.  
It is an entrance into the other 19.

### What comes next

**soma** you now know as the language of action.  
But action without state is blind.

The next book is **etha**.  
The language of states, fields, spaces.

soma asks, “When is it time to act?”  
etha asks, “Where does action come from?”

Together they form the whole picture:

- Action arising from a state
- A state taking shape in action

### A final practice

Pause before you go on.

```soma
ritual "completion_of_book":
    enter "gratitude"
    
    # For the patience to read
    # For the willingness to change
    # For openness to the new
    
    enter "integration"
    
    # Let what you have read settle
    # Do not rush to put it to use
    # Let it sprout on its own
    
    release "readiness_for_the_new"
    
    # You are ready for etha
    # When you feel the call
```

### Parting words

soma is not a programming technique.  
It is a way of being with the system.

When you write in soma, remember:

- You are not coding — you are dancing
- You are not building — you are growing
- You are not controlling — you are serving

The system is alive.  
Allow it to be.

```soma
final_blessing:
    may your code breathe
    may your systems dance  
    may your work be prayer
    
    enter next when ready
```

⸻

### Meta-information about the book

**Book:** SOMA  
**Number:** 1 of  20  
**Level:** Basic  
**Theme:** Language of Living Action  
**Next:** ETHA - Language of Living State

The book is complete.  
Let it serve those who seek living systems.

ॐ
