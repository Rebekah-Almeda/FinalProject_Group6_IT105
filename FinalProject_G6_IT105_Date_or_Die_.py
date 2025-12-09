import time
import sys


def type_text(text, delay=0.02):
    for char in text:
        print(char, end="", flush=True)
        time.sleep(delay)
    print() 


def get_player_name():
    """Gets the player's name."""
    name = input("Enter your name: ")
    time.sleep(1)
    return name


def display_menu():
    """Displays the main menu and gets the player's choice."""
    type_text("\n1. Start Game")
    type_text("2. Quit Game\n")
    print("==============================================================")

    while True:
        choice = input("Enter your choice (1 or 2): ")
        print("==============================================================")
        if choice in ["1", "2"]:
            return choice
        else:
            print("Invalid choice. Please enter 1 to Start or 2 to Quit.")


def run_date(date_number, interactions_list):
    """
    Runs a single date with 4 fixed interactions, followed by a final,
    non-interactive scene if the date flow contains 5 or more scenes.
    Returns True if the date is successful (3+ hearts), False otherwise.
    """
    type_text(f"\n--- Date {date_number}: {interactions_list['setting']} ---", 0.03)
    hearts = 3
    # Tracks the result of the previous choice for the next scene
    last_choice_code = None

    # Get all scenes (up to 5 )
    date_interactions = interactions_list["scenes"]

    # Only the first 4 scenes are interactive
    interactive_scenes = min(4, len(date_interactions))

    for interaction_index, interaction in enumerate(date_interactions[:interactive_scenes]):
        time.sleep(1.0)
        type_text("\nScene:", 0.03)

        # Determine which scene dialogue to display based on the previous choice
        if interaction_index == 0:
            # First scene always uses the base scene text
            scene_text = interaction["scenes"]
        else:
            # For next scenes, checks the last choice and shows the corresponding dialogue
            if last_choice_code == "A":
                scene_text = interaction.get("previous_choice_a_scene", interaction.get("scenes"))
            elif last_choice_code == "B":
                scene_text = interaction.get("previous_choice_b_scene", interaction.get("scenes"))
            elif last_choice_code == "C":
                scene_text = interaction.get("previous_choice_c_scene", interaction.get("scenes"))
            else:
                # Fallback, should not happen after the first scene
                scene_text = interaction["scenes"]

        type_text(scene_text, 0.02)
        print("==============================================================")
        time.sleep(0.6)

        # 3 choices to pick from
        type_text(f"\nA. {interaction['good_option']}", 0.02)
        type_text(f"B. {interaction.get('best_option')}", 0.02)
        type_text(f"C. {interaction['bad_option']}", 0.02)
        type_text(f"Current Hearts: {hearts}", 0.02)

        while True:
            choice = input("Your choice (A, B or C): ")
            if choice.lower() == "a":
                hearts += 1
                type_text("Good Move! +1 Heart!", 0.03)
                print("==============================================================")
                last_choice_code = "A"
                break
            elif choice.lower() == "b":
                hearts += 2
                type_text("THAT COULDN'T HAVE BEEN A BETTER CHOICE! +2 Hearts!", 0.03)
                print("==============================================================")
                last_choice_code = "B"
                break
            elif choice.lower() == "c":
                hearts -= 2
                type_text("Uh-oh! Bad Move! -2 Hearts!", 0.03)
                print("==============================================================")
                last_choice_code = "C"
                break
            else:
                type_text("Invalid option. You must choose A, B, or C.", 0.02)

    # Handle the scene 5, the non-interactive scene
    if len(date_interactions) > 4:
        conclusion_scene = date_interactions[4]
        time.sleep(1.0)
        type_text("\n--- Conclusion Scene ---", 0.03)

        # Determine which conclusion dialogue to display based on the last choice
        if last_choice_code == "A":
            scene_text = conclusion_scene.get("previous_choice_a_scene", conclusion_scene.get("scenes"))
        elif last_choice_code == "B":
            scene_text = conclusion_scene.get("previous_choice_b_scene", conclusion_scene.get("scenes"))
        elif last_choice_code == "C":
            scene_text = conclusion_scene.get("previous_choice_c_scene", conclusion_scene.get("scenes"))
        else:
            scene_text = conclusion_scene.get("scenes")
            
        type_text(scene_text, 0.02)
        print("==============================================================")


    print("\n--- Date Result ---")
    print(f"Final Hearts: {hearts}")

    if hearts >= 3:
        print("SUCCESSFUL DATE!")
        return True
    else:
        print("FAILED DATE.")
        return False


def main_game():
    #The main function to run the dating sim
    print("\n==============================================================")
    type_text("DATE OR DIE DATING SIM".center(62), 0.05)
    print("==============================================================")
    time.sleep(1)

    player_name = get_player_name()
    print("==============================================================\n")
    type_text(
        f"Hello, {player_name}! Are you ready to date... or die?",
        0.03,
    )
    time.sleep(1)

    choice = display_menu()

    if choice == "2":
        print("Game quit. See you next time!")
        return

    date_flows = [
        {
            "setting": " Date 1: The Restaurant",
            "scenes": [
                {
                    # SCENE 1 
                    "scenes": (
                        "The neon sign of the restaurant pulses red, reflecting in your nervous eyes. 7:05 PM. Five minutes late.\n\n"
                        "You check your phone, zooming in on her profile one more time just to make sure you don’t end up with the wrong person..\n\n\n"
                        "Reia Nightingale.\n\n\n"
                         "22 years old, not much to say on her bio other than she likes adventures and adrenaline.\n\n"
                         "“Before anything, we decided that we'd go on 3 dates no matter what the outcome of the 1st and 2nd dates...”\n\n"
                        "The easy confidence you had online has evaporated. What if she’s someone else and you’ve been catfished the whole time? \nIs this your last night tonight? Will you be put in a box and shipped to Madagascar?\n\n"
                        "​A shadow stretches toward you. You look up.\n\n\n"
                        "​It's her.\n\n\n"
                        "“Why the long face, darlin’?” She greeted, a smirk resting upon her lips.\n\n"
                        "She was tall, standing with a casual confidence, her black, silk polo complimenting her frame.\n\n"
                        "\"She made her way across the table and pulled out the chair across your seat, her gaze kept on you as if you were something to be studied.\"\n\n"
                    ),
                    "good_option": (
                        "“You look beautiful tonight.”\n"
                    ),
                    "best_option": (
                        "“I didn't expect you to look so…”\n"
                    ),
                    "bad_option": (
                        "“You were late.”\n"
                    ),
                },
                {
                    # SCENE 2 dialogue viriations 
                    "previous_choice_a_scene": (
                        "“You look beautiful tonight.”\n\n"
                        "You managed to let out, your voice softer than you intended. \nYou managed to catch her stare as she sat down, noticing the glint of amusement in her eyes.\n\n"
                        "“Well, aren’t you a real charmer?” She mused, leaning towards you while placing her elbow on the cloth-dressed table, \nresting her face on her palm with ease.\n\n"
                        "“And you clean up nice yourself, darlin’,” she added, her eyes flashing playfully. \n“Though I will admit, seeing the look on your face earlier, I thought you were about to bolt. \nWhat was going through that head of yours? Were you expecting me to be an axe murderer?”\n"
                        "She chuckled lightly, a low, captivating sound. You can feel your heart hammering against your chest.\n\n"
                        "“Speaking of captivating things,” she continued, straightening slightly and picking up the sleek, leather-bound menu. \n“I’m absolutely starving. Maybe we should put an order in and get some food in us first, calm those nerves of yours. \nWhat do you say? Anything catch your eye?”\n"
                    ),
                    "previous_choice_b_scene": (
                        "“I didn't expect you to look so…”\n\n"
                        "You cut yourself off, feeling the heat rise in your face. The word that was stuck in your throat. \n‘Intimidating’ was definitely not the right thing to say to a first date who was already studying you like a specimen.\n"
                        "A mischievous smile spread across her lips. She didn't seem bothered by your incomplete sentence; in fact, she seemed delighted by your fluster.\n\n"
                        "“So… what?”\n\n"
                        "she prompted, her voice low and husky, pushing you to finish the thought.\n\n"
                        "She leaned back in her chair, crossing one long leg over the other, radiating effortless confidence. \n“So glamorous? So much better than my profile pictures? Don't leave me hanging, darlin’.” \n\n"
                        "“Honestly, You look more… intense. I think your profile pictures really undersold your whole vibe. \nYou have this easy confidence that’s pretty striking in person.”\n\n"
                        "Reia smiled, pleased. “I'll take ‘intense’ over ‘boring’ any day. Thanks, darlin’. You’re too sweet.”\n\n"
                        "She then reached for the menu and slid one toward you.\n\n"
                        "“But all this excitement has made me starvin’. Before we get into the heavy stuff, how about we get some food in us? \nI need fuel for this date. Anythin’ on this menu look good to you?”\n\n"
                    ),
                    # choices
                    "previous_choice_c_scene": (
                        "“You were late.”\n\n"
                        "The words came out a bit harsher than you intended, the nervousness quickly replaced by a touch of irritation mixed with relief. \nYou couldn't help but notice that she didn't seem surprised by your complaint.\n\n"
                        "Reia just tilted her head, maintaining her confident smirk. She didn't apologize. Instead, she offered a teasing counter-challenge.\n\n"
                        "“And you were waiting,”\n\n"
                        "she countered smoothly, her eyes gleaming with amusement.\n\n"
                        "“I knew you would. Relax, darlin’. A little anticipation never hurt anyone. Besides,”\n\n"
                        "she leaned forward just enough to make you hold your breath, “now that I’m here, you can finally stop stressing out and enjoy the view.”\n\n"
                        "She then settled back, picking up the menu and sliding the other one toward you with an air of finality.\n\n"
                        "“Consider my tardiness my one strike for the evening,”\n\n"
                        "she stated, her tone shifting slightly to be more grounded.\n\n"
                        "“Now that we’ve established that, let's talk about the only thing that matters right now: getting some food. I'm famished. What looks good to you?”\n\n"
                        "\n\n"
                    ),
                    "good_option": (
                        "“I’ll have what you’re having.”\n"
                    ),
                    "best_option": (
                        "Order a big meal\n"
                    ),
                    "bad_option": (
                        "Order something light\n"
                    ),
                },
                {
                    # SCENE 3 - Dialogue variations 
                    "previous_choice_a_scene": (
                        "“I'll have what you're having,” you said, putting the menu down.\n\n"
                        "​Reia smiled, pleased, as if you had passed a small test.She didn't hesitate.\n\n"
                        "​“Perfect. I was going to get the chef's special, the Sichuan Hot Pot. It's supposed to be incredible, but it's a lot of food”\n\n"
                        "She paused, her eyes challenging yours. “Hope you can handle the heat, darlin'. I don't go for anything mild.”\n\n"
                        "She signaled the waiter and placed the order for both of you, then turned her full attention back to you, the menus now gone.\n\n"
                        "Reia chuckled, a low sound that vibrated in your chest. “Brave,” she mused, tracing the rim of her water glass as returned her gaze to you.\n\n"
                        "“Or maybe just reckless. Following a stranger into the fire blindly? That’s a good way to get burned, darlin’.”\n\n"
                        "​She tilted her head, analyzing you like a puzzle she was about to disassemble.\n\n"
                        "“But I suppose danger is part of the appeal, isn't it? That’s why you’re still sitting there.”\n\n"
                        "She locked eyes with you, her gaze intense and unwavering.\n\n"
                        "“So, let’s cut the small talk. You’ve matched my bet. Now show me your hand. What is it you’re dying to ask me?”\n\n"
                    ),
                    "previous_choice_b_scene": (
                        "You order a big meal. You figure, if you're going to be nervous, at least you won't be hungry.\n\n"
                        "​Reia's eyes widened, then she let out a delighted, hearty laugh that drew a few glances from other tables. \nIt was infectious.\n\n"
                        "“Now that's what I'm talkin' about!” she exclaimed, slapping the table lightly.\n\n"
                        "“A person of culture. \nI was worried you were going to stick to the salad, but you clearly understand the finer things in life. \nExcellent choice, darlin'. \nI'm goin' with the same thing, but I'm adding a side of their truffle fries because they are divine, and I'm not sharing.”\n\n"
                        "​She leaned in, lowering her voice conspiratorially. \n“This is gonna be the best part of our date, I can already tell.”\n\n"
                        "The waiter arrived, looking weary, but you didn't hesitate. \nYou ordered the 'Hunter’s Feast', a platter meant for two.\n\n"
                        "​Reia raised a brow, and for a second, the dangerous edge in her eyes was replaced by genuine, hungry approval. \nShe turned to the waiter.\n\n"
                        "​“Make that two” she commanded, her voice commanding the space. \n“And bring a round of your strongest dark ale. We have a thirst to quench.”\n\n"
                        "​The waiter looked between the two of you, swallowed hard, and nodded before retreating quickly.\n\n"
                        "​Reia leaned back, crossing her arms. The way she looked at you changed; she was no longer looking at a victim, but perhaps an accomplice.\n\n"
                        "​“Bold,” she purred, a dangerous smirk playing on her lips. “I like someone with an appetite. \nUsually, people are too busy trying to impress me to actually eat. \nIt makes me wonder what else you have an appetite for.”\n\n"
                        "​She leaned forward, invading your personal space across the table. Her scent—something like gunpowder and cinnamon—filled your senses.\n\n"
                        "Wait, gunpowder?\n\n"
                        "“So, you’ve got guts. Let’s see if you’ve got the wits to match. The food won't be here for a while. Take your shot, darlin’. \nAsk me whatever you want. But be careful...”\n\n“I might actually answer.”\n\n"
                      ),
                    "previous_choice_c_scene": (
                        "You order something light.\n\n"
                        "Reia looked genuinely disappointed, leaning back in her seat.\n\n"
                        "“Awww, come on! Their menu looks this good, and that’s all you’re getting? Or are you saying that I ain't worth spending all that on? I'm quite hurt by that...”\n\n"
                        "She caught your anxious expression and let out a light laugh.\n\n"
                        "“Haha, I'm kidding, darlin'. Guess I'll just help myself then.”\n\n"
                        "She pointed at your menu. “But when you do get hungry, I'll give you half of mine, okay?”\n\n"
                        "A waiter materialized at the edge of the table, pen poised over his pad. You ordered the house salad, mumbling slightly.\n\n"
                        "​Reia didn't even look at the menu. She locked eyes with the waiter, her smile sharp enough to cut glass.\n\n"
                        "“I'll take the 16-ounce ribeye. Rare. Actually, make it blue. And bring an extra plate.”\n\n"
                        "​The waiter blinked, intimidated. “An extra plate, ma'am?”\n\n"
                        "​“For them,” she jerked her chin toward you. “They think they’re not hungry, but I like to share. That'll be all.”\n\n"
                        "​As the waiter scurried away, Reia turned that predatory gaze back to you.\n\n"
                        "The silence stretched, heavy and thick. She drummed her fingers on the table—a slow, rhythmic tap, tap, tap.\n\n"
                        "​“You play it safe,” she observed, her voice dropping an octave, smooth like velvet over gravel. “I can tell. You like to dip a toe in the water while I prefer to dive off the cliff.”\n\n"
                        "​She propped her chin in her hand, her eyes dark and unreadable.\n\n"
                        "“But you’re here, aren't you? Sitting across from a girl who clearly spells trouble.\n\n"
                        "So, tell me, darlin’... since we have twenty minutes before I start force-feeding you steak... what’s the burning question on your mind? What is it you think you need to know to survive this date?”\n\n"

                    # choices
                    ),
                    "good_option": (
                        "“What exactly do you do for work?”\n"
                    ),
                    "best_option": (
                        "If a gunman burst in right now, would you use me as a human shield or a distraction?\n"
                    ),
                    "bad_option": (
                        "Are you in some kind of trouble?\n"
                    ),
                },
                {
                    # SCENE 4 - Dialogue variations 
                    "previous_choice_a_scene": (
                        "“What exactly do you do for work?”n\n"
                        "Reia didn’t groan—she actually looked intrigued, as if she wasn’t expecting you to ask something real. \nThe sharp edge in her expression softened, curiosity replacing her earlier intensity.\n\n"
                        "“Work, huh? Bold move. Most people are too scared to ask anything that personal on the first date,” she said with a playful smirk.\n\n"
                        "She picked up a steak knife, but instead of menace, she spun it between her fingers casually, like a party trick. \nThe blade caught the red neon light as she spoke.\n\n"
                        "“I handle… let’s call it high-stakes problem-solving. Dangerous shipments, delicate issues, messy situations that need cleaning up. \nI make sure things go where they need to go, and that certain problems stay solved.”\n\n"
                        "She leaned forward, eyes gleaming with pride and mischief.\n\n"
                        "“I love what I do. Keeps life interesting.”\n\n"
                        "“Ask more like that, darlin’. You might actually impress me before the food arrives.”\n\n"

                    ),
                    "previous_choice_b_scene": (
                        "“If a gunman burst in right now, would you use me as a human shield or a distraction?”\n\n"
                        "Reia froze. Then, a slow, predatory grin spread across her face, genuine and sharp. \nShe leaned across the table, her eyes darting to the front door, then the kitchen, then back to you, calculating.\n\n"
                        "“Distraction. 100%,” she answered without hesitation, her voice dropping to a thrilling whisper. \n“I’d scream, toss you right into his line of fire to draw his aim high. \nWhile he’s busy putting holes in your nice shirt, I’d slide under the table, disable his knees with this steak knife, \nand finish the job before you hit the floor.”\n\n"
                        "She chuckled, looking at you with dilated pupils, as if the scenario was the most romantic thing she’d ever heard.\n\n"
                        "“It would be tragic, darlin'. But my, it would be cinematic. Don’t you think?”\n\n"
                    ),
                    "previous_choice_c_scene": (
                        "“Are you in some kind of trouble?”\n\n"
                        "The air at the table turned absolute zero.\n\n"
                        "Reia didn't move, but her posture shifted from relaxed to coiled.\n\n"
                        "Her eyes flicked to the reflection in the window, then snapped onto yours, cold and devoid of humor.\n\n"
                        "“Define trouble,” \n\n"
                        "she said, her voice devoid of the southern charm from moments ago.\n\n"
                        "“And while you're at it, tell me why you're asking. You a cop? A journalist? Or just stupid?”\n\n"
                        "She reached under the table. You heard the distinct click of something metallic being unsnapped.\n\n"
                        "“I’m here to eat, darlin’. If I was in trouble, you wouldn't be sitting there asking about it. You’d be on the floor bleeding out because of the two guys in the grey suits by the door who have been watching us since we sat down.”\n\n\n"
                        "“So, drop it.”\n\n"
                    # choices
                    ),
                    "good_option": (
                        "“I think I need a drink.”\n"
                    ),
                    "best_option": (
                        "“You're terrifying. It's hot.”\n"
                    ),
                    "bad_option": (
                        "“Is it too late to run?”\n"
                    ),
                },
                {
                    # SCENE 5: The Conclusion (Date 1)
                    "previous_choice_a_scene": (
                        "“I think I need a drink.”\n\n"
                        "Reia let out a short, approving hum. “Smartest thing you've said all night.”\n\n"
                        "Just then, the waiter arrived, shaking slightly as he deposited two glasses of dark, frothy ale and a bottle of whiskey on the table. \nHe backed away without a word.\n\n"
                        "Reia uncorked the whiskey immediately, pouring a generous shot into her ale, then doing the same for yours without asking.\n\n"
                        "“Liquid courage,” she said, sliding the glass toward you. “You're gonna need it if you plan on keeping up with me. Drink up, darlin’. It dulls the fear.”\n\n"
                    ),
                    "previous_choice_b_scene": (
                        "“You are terrifying. It’s hot.”\n\n"
                        "Reia blinked, surprised. Then she threw her head back and laughed—a loud, genuine sound that made the cutlery rattle.\n\n"
                        "“Oh, you have a death wish,” she grinned, looking at you with new appreciation. “I like that. Most men run when the claws come out, but you? You want to pet the tiger.”\n\n"
                        "The waiter arrived with the drinks. She grabbed hers, her eyes never leaving yours, sparking with electricity.\n\n"
                        "“Fine then. Let’s play with fire,” she purred, raising her glass. “But don't come crying to me when you get burned.”\n\n"
                    ),
                    "previous_choice_c_scene": (
                        "“Is it too late to run?”\n\n"
                        "Reia didn't laugh. She just stared at you, her expression unreadable. Slowly, she reached out and grabbed your wrist. Her grip was iron-strong.\n\n"
                        "“Oh, honey,” she whispered, her thumb pressing against your pulse point. \n“I’m wearing six-inch heels, and I’d still catch you before you hit the door. Besides...”\n\n"
                        "The waiter placed the drinks down, looking terrified of the woman holding you hostage.\n\n"
                        "Reia released you, picking up her glass with a smirk. \n“The hunt is the best part. Don't spoil the fun by giving up before the appetizers arrive. Sit. Drink.“\n\n"
                        "Reia raised her glass high, the amber liquid catching the dim light.\n\n"
                        "“To a night neither of us will forget,” she toasted, her voice smooth and ominous. \n\n“...Assuming we both make it to dessert.”\n\n"
                    ),
                },
            ],
        },
        {
            "setting": " Date 2: Amusement Park",
            "scenes": [
                {
                    # SCENE 1 
                    "scenes": (
                        "The text on your phone screen glows with a simple message sent two hours ago: \nMain Entrance. 8 PM. Don't be late, or I start shooting the mascots.\n\n"
                        "Now, you stand amidst the chaos of the Wonder-World Amusement Park. It’s an assault on the senses—\nthe cloying scent of stale popcorn and diesel fuel, the manic jingle of calliope music, and the distant, \nrhythmic screaming from the roller coasters.\n\n"
                        "It’s been a week since the restaurant.\n\n"
                        "You check your watch. 8:00 PM on the dot.\n\n\n"
                        "“Bang.”\n\n\n"
                        "Warm breath hits your ear, followed by the cold poke of a finger against your spine, mimicking the barrel of a gun.\n\n"
                        "You jump, spinning around.\n\n"
                        "Reia is standing there, grinning. She looks deceptively normal tonight—ripped black jeans, combat boots, and a cropped leather jacket over a white tank top.\n\n"
                        "But you notice the way her eyes are constantly scanning the crowd, tracking exit routes and security cameras even while she smiles at you.\n\n"
                        "“You’re jumpy,” she teases, lowering her hand and stepping into your personal space. \nShe reaches out, straightening your collar with a possessive familiarity. \n“I like that. Keeps your reflexes sharp.”\n\n"
                        "She glances up at the towering, flashing Ferris wheel, then back to you.\n\n"
                        "“So, darlin’,” she purrs, the noise of the crowd fading into the background as she focuses entirely on you. \n“I promised you a second date. And since you survived dinner, I figured we’d try something with a little more... velocity.” \n“I hope you have a strong stomach.”\n\n"
                    ),
                    # choices
                    "good_option": (
                        "“I'm just happy to see you didn't have to work tonight.”\n"
                    ),
                    "best_option": (
                        "“Please tell me we aren't here to assassinate a clown.”\n"
                    ),
                    "bad_option": (
                        "“An Amusement Park”\n"
                    ),
                },
                {
                    # SCENE 2 Dialogue variations
                    "previous_choice_a_scene": (
                        "“I'm just happy to see you didn't have to work tonight.”\n\n"
                        "Reia’s expression softened—not gentle, just dangerous in a different way. \nLike a tiger choosing to purr instead of bite. \nShe stepped close, her thumb brushing your collarbone.\n\n"
                        "“Work is never far, darlin’,” she murmured. “Phone’s on vibrate, piece tucked in my waistband. But tonight…” \nher eyes lingered on yours, sharp and searching, “I decided you’re a priority. Don’t let it go to your head. \nI just hate leaving things unfinished. And we have plenty of unfinished business.”\n\n"
                        "She pulled away, snatching a sticky park map and snapping it open like a battle plan.\n\n"
                        "Her eyes flicked up, daring you.\n\n"
                        "“Your call. Speed, height, or fear. Pick our first poison—don’t disappoint me.”\n\n"
                        "She held the map out for you to see. Three attractions were circled in red marker—circles she must have made before you even arrived.\n\n"
                    ),
                    "previous_choice_b_scene": (
                        "“Please tell me we aren't here to assassinate a clown.”\n\n"
                        "“Oh, you’re learning. But no. Clowns are too messy. Too much greasepaint, too many witnesses.”\n\n"
                        "She hooked her arm through yours, pulling you close, leather cool and grip warm. \n“Though if one of them looks at me wrong, I won’t be responsible. I have a low tolerance for pantomime.”\n\n"
                        "Her voice dropped near your ear. \n“Relax. Tonight isn’t business. It’s a stress test. I want to see how high I can get your heart rate before you pass out. \nCall it… field training.”\n\n"
                        "She snapped open a crumpled map like a war plan, tapping three red-circled rides.\n\n"
                        "“Speed, height, or fear,” she challenged, eyes glittering. \n“Pick the poison. Make me feel something.”\n\n"
                    ),
                    "previous_choice_c_scene": (
                        "“An amusement park? This feels a little childish.” You laugh, eyeing the carousel lights.”\n\n"
                        "Reia’s excitement dies instantly. She steps back, hand dropping from your collar, expression flat.\n\n"
                        "“Wow. You really know how to kill a mood, don’t you?”\n\n"
                        "She looks around at the noise and neon, then back at you, unimpressed.\n\n"
                        "“It’s not about stuffed bears. It’s about speed, chaos, losing control. \nBut if you’re too ‘grown-up’ for that, tonight’s going to be painfully boring... \nI thought you had a wild streak… maybe you’re just another suit.”\n\n"
                        "She snaps open a sticky park map like a battle plan, tapping three red-circled rides.\n\n"
                        "“I don’t care about carousels or tea cups unless I can shoot out the hydraulics. I want speed, height, or fear.”\n\n"
                        "Her eyes lock onto yours, daring you.\n\n"                        
                        "“Pick our poison. Make me feel something.”\n\n"
                    ),
                    # choices
                    "good_option": (
                        "The House of Mirrors: A disorienting maze with strobe lights and sudden jump scares.\n"
                    ),
                    "best_option": (
                        "The Sky-High Drop: A rusting tower that drops riders 200 feet in freefall.\n"
                    ),
                    "bad_option": (
                        "The Carousel\n"
                    ),
                },
                {
                    # SCENE 3 Dialogue variations
                    "previous_choice_a_scene": (
                        "The House of Mirrors\n\n\n"
                        "“Psychological warfare. Classy,” Reia murmured as she led you inside.\n\n"
                        "The neon maze warped into endless reflections, five Reias smirking back at you at once.\n\n"
                        "“Careful,” her voice echoed from everywhere.“It’s easy to lose yourself here. Or lose me.”\n\n"
                        "You touched a reflection and hit cold glass. A warm breath brushed your neck.\n\n"
                        "“Wrong one,” She whispered.\n\n"
                        "You spun, but she was already slipping between the mirrors like a predator at play. She wasn’t scared—she was hunting.\n\n"
                        "She appeared at the end of a corridor, leaning against a mirror that stretched into infinity behind her.\n\n"
                        "“Come find me,” she challenged. “Pick wrong, and I might just leave you here.”\n\n"
                        "-\n\n"
                        "Eventually, you’re back on the midway. Reia’s restless again, scanning shadows. She needs a target.\n\n"
                        "She stops at a Shooting Gallery.\n\n"
                        "A greasy carnie smirks. “Win a prize for the pretty lady? Five bucks, three shots.”\n\n"
                        "Reia slaps down a ten. “Keep the change. I only need one.”\n\n"
                        "She inspects the BB rifle, annoyed. “Sight’s off. Barrel’s bent. Pressure’s weak.”\n\n"
                        "Then she holds it out to you, butt-first, as casually as if she were handing over a real weapon.\n\n"
                        "“You want to impress me, darlin’?” she asks, eyes cold and eager.\n\n"
                        "“Prove you can make a bad gun work.”\n\n"
                        "“”\n\n"
                    ),
                    
                    "previous_choice_b_scene": (
                        "The Sky-High Drop\n\n\n"
                        "“Now you’re speaking my language,” Reia grinned, dragging you toward the towering metal spire.\n\n"
                        "The line was short—everyone else seemed smart enough to stay away. \n harness slammed down over your shoulders, and as the ride climbed, click by agonizing click, Reia didn’t look at the view. \nShe looked at you.\n\n"
                        "Wind whipped her hair, but her eyes were locked on yours, blown wide with anticipation. “Heart rate check,” she yelled, pressing a hand to your chest. “Scared, darlin’?”\n\n"
                        "The clicking stopped. Silence. Suspended over the world.\n\n"
                        "“Don’t scream,” she whispered, smiling like a knife. “Laugh.\n\n\n"
                        "DROP.\n\n\n"
                        "The fall ripped the air from your lungs. Beside you, Reia’s laughter cut through the wind—wild, thrilled, unhinged.\n\n"
                        "-\n\n"
                        "Eventually, you’re back on the midway. Reia’s energy spikes, hunting for something to focus on. She stops at a Shooting Gallery.\n\n"
                        "The carnie grins. “Win a prize for the lady? Five bucks, three shots.”\n\n"
                        "Reia slaps down a ten. “Keep the change. I only need one.”\n\n"
                        "She inspects the BB rifle, annoyed by its flaws.\n\n"
                        "“Sight’s off, barrel’s bent, pressure’s weak,” she mutters—like she’s evaluating a murder weapon.\n\n"
                        "Then she holds it out to you, butt-first, eyes challenging.\n\n"
                        "“You want to impress me, darlin’?”\n\n"
                        "“Make a bad gun work.”\n\n"
                        "\n\n"
                      ),
                    "previous_choice_c_scene": (
                        "The Carousel\n\n\n"
                        "Reia stopped dead, squinting at the painted ponies bobbing to a cheerful waltz. \nThen she looked at you. \nThen back at the carousel.\n\n"
                        "“You’re joking,” she said flatly.\n\n"
                        "“It’s… classic?” you tried.\n\n"
                        "She groaned like you’d stabbed her and reluctantly paid for tickets. \nShe refused the horses, sitting stiffly on a stationary bench with her arms crossed, \nglaring at toddlers like they’d personally offended her existence.\n\n"
                        "As the slow, jingly rotation began, she stared at you with dead, betrayed eyes.\n\n"
                        "“I’m going to kill you,” she said conversationally over the music. \n“I’ll strangle you, bury you under this glitter trap, and no jury will convict me.”\n\n"
                        "She checked her watch, disgusted.\n\n"
                        "“I’ve taken shrapnel more entertaining than this.”\n\n"
                        "-\n\n"
                        "Eventually, you’re back on the midway. Reia’s restless again, needing a target. She stops at a Shooting Gallery.\n\n"
                        "The carnie smirks. “Win a prize for the lady? Five bucks, three shots.”\n\n"
                        "Reia slams down a ten. “Keep it. I only need one.”\n\n"
                        "She inspects the BB rifle like it’s evidence.\n"
                        "“Sight’s off. Barrel’s bent. Pressure’s weak.”\n\n"
                        "Then she offers it to you, butt-first, eyes daring you.\n\n"
                        "“You want to impress me, darlin’?”n"
                        "“Let’s see if you can make a bad gun work.”\n\n"
                        "\n\n"
                    ),
                    # choices
                    "good_option": (
                        "Take the gun and try your best to hit the target.\n"
                    ),
                    "best_option": (
                        "Lean in and whisper, “Is this really fair to the carnie? You're a pro.”\n"
                    ),
                    "bad_option": (
                        "“I've never fired a gun in my life. You do it.”\n"
                    ),
                },
                {
                    # SCENE 4 Dialogue variations
                    "previous_choice_a_scene": (
                        "You take the gun and try your best to hit the target.\n\n"
                        "You shoulder the rifle, squinting down the sight. You exhale and squeeze the trigger. \nPop. \nThe BB flies wildly to the left, hitting the metal rim.\n\n"
                        "You adjust and fire again. Pop. This time it hits the dirt below the target.\n\n"
                        "“The barrel is bent,” you mutter, frustrated.\n\n"
                        "Reia watched you with amusement, shaking her head. \n“It is,” she agreed, stepping in behind you. \nShe reached around your arms, her chest pressing against your back, and took the gun from your hands. \n“But a poor workman blames his tools, darlin’.”\n\n"
                        "She didn't even shoulder it properly. \nShe held it loosely, compensated for the curve of the barrel by aiming three inches to the right, \nand fired three times in rapid succession.\n\n\n"
                        "Ding. Ding. Ding.\n\n\n"
                        "The red star in the center of the paper target disintegrated.\n\n"
                        "-\n\n"
                        "The carnie, pale and sweating, reached up to the top shelf. His hands shook as he pulled down the biggest prize available—\na gigantic, black plush rabbit with red stitched eyes that looked slightly demonic.\n\n"
                        "“Here you go, lady,” he stammered. “Just... please go.”\n\n"
                        "Reia took the rabbit. It was nearly as big as she was. \nShe looked at it, then at you, and shoved it into your arms.\n\n"
                        "“Here,” she commanded. “Carry him. His name is ‘Bait’. \nIf anyone tries to mug us on the way out, throw him at them and run.”\n\n"
                        "She dusted off her hands, looking satisfied. \nThe adrenaline of the shot seemed to have calmed her down. \nShe looked up at the sky, where the massive Ferris Wheel was turning slowly, \nilluminating the night with purple and gold lights.\n\n"
                        "“Alright,” she said, her voice quieter now. \n“One last stop. I promised you a view, didn’t I?”\n\n"
                        "She nodded toward the Ferris Wheel.\n\n"
                        "“It’s slow. It’s boring. But...”\n\n"
                        "She glanced at you, her expression unreadable.\n"
                        "“It’s high up. And I need to sit down before I decide to rob the cotton candy stand.”\n\n"


                    ),
                    "previous_choice_b_scene": (
                        "You lean in and whisper, “Is this really fair to the carnie? You’re a pro.”\n\n"
                        "Reia paused, the corner of her mouth twitching upward into a dangerous, pleased smirk. \nShe looked at you sideways, her eyes dark and heavy‑lidded.\n\n"
                        "“Fair?” she whispered back, her voice like silk. \n“Darlin’, if you’re looking for fair, you’re on the wrong date. I don’t play fair. I play to win.”\n\n"
                        "She turned back to the target, raising the rifle with one hand. \nShe didn’t even seem to look down the sights.\n\n\n"
                        "Crack.\n\n\n"
                        "One shot. \nPerfect center. \nThe entire paper target ripped in half and fluttered to the ground. \nShe tossed the gun onto the counter and winked at the carnie, \nwho looked like he wanted to crawl under the booth.\n\n"
                        "—\n\n"
                        "The carnie, pale and sweating, reached up to the top shelf. His hands shook as he pulled down the biggest prize available—\na gigantic, black plush rabbit with red stitched eyes that looked slightly demonic.\n\n"
                        "“Here you go, lady,” he stammered. “Just... please go.”\n\n"
                        "Reia took the rabbit. It was nearly as big as she was. \nShe looked at it, then at you, and shoved it into your arms.\n\n"
                        "“Here,” she commanded. “Carry him. His name is “Bait”. \nIf anyone tries to mug us on the way out, throw him at them and run.”\n\n"
                        "She dusted off her hands, looking satisfied. \nThe adrenaline of the shot seemed to have calmed her down. \nShe looked up at the sky, where the massive Ferris Wheel was turning slowly, \nilluminating the night with purple and gold lights.\n\n"
                        "“All right,” she said, her voice quieter now. \n“One last stop. I promised you a view, didn’t I?”\n\n"
                        "She nodded toward the Ferris Wheel.\n\n"
                        "“It’s slow. It’s boring. But...” She glanced at you, her expression unreadable. \n“It’s high up. And I need to sit down before I decide to rob the cotton candy stand.”\n\n"
                    ),
                    "previous_choice_c_scene": (
                        "“I’ve never fired a gun in my life. You do it.”\n\n"
                        "Reia shrugged, completely unbothered by your lack of lethal skills.\n\n"
                        "“Suit yourself,” she said, a glint of excitement returning to her eyes. “More for me, then.”\n\n"
                        "She turned to the counter, her demeanor shifting instantly from casual date to cold professional. \nShe didn’t aim; she just pointed.\n\n"
                        "Pop‑pop‑pop.\n\n"
                        "Three Shots.\n\n"
                        "One hole.\n\n"
                        "The red star was gone, replaced by the empty void of the booth behind it. \nShe set the gun down on the counter with a heavy clack, blowing a stray hair out of her face.\n\n"
                        "“Too easy,” she murmured. “I didn’t even have to account for windage.”\n\n"
                        "—\n\n"
                        "The carnie, pale and sweating, reached up to the top shelf. His hands shook as he pulled down the biggest prize available—\na gigantic, black plush rabbit with red stitched eyes that looked slightly demonic.\n\n"
                        "“Here you go, lady,” he stammered. “Just... please go.”\n\n"
                        "Reia took the rabbit. It was nearly as big as she was. \nShe looked at it, then at you, and shoved it into your arms.\n\n"
                        "“Here,” she commanded. “Carry him. His name is “Bait”. \nIf anyone tries to mug us on the way out, throw him at them and run.”\n\n"
                        "She dusted off her hands, looking satisfied. \nThe adrenaline of the shot seemed to have calmed her down. \nShe looked up at the sky, where the massive Ferris Wheel was turning slowly, \nilluminating the night with purple and gold lights.\n\n"
                        "“All right,” she said, her voice quieter now. \n“One last stop. I promised you a view, didn’t I?”\n\n"
                        "She nodded toward the Ferris Wheel.\n\n"
                        "“It’s slow. It’s boring. But...” She glanced at you, her expression unreadable. \n“It’s high up. And I need to sit down before I decide to rob the cotton candy stand.”\n\n"                   
                    ),
                    # choices
                    "good_option": (
                        "“I thought you hated the slow rides?”\n"
                    ),
                    "best_option": (
                        "“Only if I can hold your hand. I'm afraid of heights.”\n"
                    ),
                    "bad_option": (
                        "““I guess we’ll both die of boredom up there…”\n"
                    ),
                },
                {
                    # SCENE 5: The Conclusion (Date 2)
                    "previous_choice_a_scene": (
                        "Reia laughed low in her throat, stepping into the gently rocking gondola. \nShe sat down, patting the empty space right next to her instead of the seat across.\n\n"
                        "“I don't need to shake the cart to rattle you, darlin',” she teased, her eyes glinting in the purple light. \n“I can do that just by sitting close. Get in.”\n\n"
                    ),
                    "previous_choice_b_scene": (
                        "“Only if I can hold your hand. I’m afraid of heights.”\n\n"
                        "Reia’s gaze dropped to your hands, then back to your face. \nThe predatory look was gone, replaced by a fierce, protective intensity.\n\n"
                        "“You don’t need to be afraid,” she whispered, her voice firm. \nShe laced her fingers through yours, her grip tight and grounding. \n“I’ve got you. Nothing touches you while I’m here. Gravity included.”\n\n"
                    ),
                    "previous_choice_c_scene": (
                        "The ride ends, and you step off, feeling the weight of your own sulkiness.\n\n"
                        "Reia smirks, holding “Bait” and shaking her head. “Next time, try enthusiasm—it suits you better than gloom.”\n\n"
                    ),
                },
            ],
        },
        {
            "setting": "Date 3: Reia's 'family",
            "scenes": [
                {
                    #scene 1
                    "scenes": (
                        "Reia wasn’t kidding about the “safe house.”\n\n"
                        "You stand before a nondescript, red-brick warehouse. \nThe windows are painted black, and a flickering streetlamp provides the only light. \nThe only entry is a heavy, reinforced steel door.\n\n"
                        "“Charming, isn’t it?” Reia quipped, adjusting her jacket. “Home sweet home.”\n\n"
                        "She approached the steel slab and punched a complicated, rhythmic code against the metal: \nKnock. Knock-knock. Pause. Thud.\n\n"
                        "A moment later, a rusted slide-slot screeched open. A pair of suspicious eyes peered out.\n\n"
                        "“Password?” a rough voice rasped from inside.\n\n"
                        "“Open the damn door, Tommy,” Reia sighed, crossing her arms. “Before I shoot the lock off.”\n\n"
                        "“Correct!”\n\n"
                        "The heavy bolts retracted. \nThe door swung inward, revealing a short, stout man in a stained white button-up, straining suspenders, and a tilted black beret. \nHe was casually resting a baseball bat on his shoulder.\n\n"
                        "“Boss!” Tommy shouted, a gravelly roar of delight. \n“You’re back! And you brought fresh meat!”\n\n"
                        "He waddled aside, grinning to reveal a gold tooth. \nAs you stepped into the dim light, Tommy circled you, poking your ribs firmly with the bat handle.\n\n"
                        "“Not bad, Boss,” Tommy mused. “This fella stands upright. Doesn’t look like a fed. Yet.”\n\n"
                        "Reia rolled her eyes, walking past him. “Put the bat away, Tommy. This is the date I told you about.”\n\n"
                        "“Scare ‘em? I’m charm personified!” Tommy protested, following.\n\n"
                        "The warehouse was open-concept, featuring a stockpile of crates marked EXPLOSIVES and a large \nround table in the center where four people eerily similar to Tommy were engaged \nin a violent game of poker.\n\n"
                        "“That’s the family,” Tommy said, gesturing with the bat. \n“Johnny, Robbie, Bonnie, and Donnie. Don’t lend money to Johnny, don’t play cards with Bonnie, and \ndon’t look Donnie in the eye.”\n\n"
                        "He pointed to a massive figure in the darkest corner silently eating a brick-sized sandwich. \n“And that big guy in the corner is Bob. He don’t say much. \nBut he’s got a grip like a hydraulic press.”\n\n"
                        "Tommy turned back to you, leaning in close. \nYou could smell the whiskey on his breath. \nHe rested his hand on his holstered pistol, his eyes gleaming.\n\n"
                        "“So, pal,” Tommy rasped, stepping into your path. \n“You survived the Boss for two dates. That either makes you brave or stupid. \nBut around here, we value family, food, whiskey, and adventure. In that order.”\n\n"
                        "He tapped the bat against his palm, his grin widening. \n“So, before you take another step into the lion’s den, tell me... What do you think of our little operation here?”\n\n"
                    ),
                    
                    "good_option": (
                        "“I think this place needs more whiskey. And I'm buying.”\n"
                    ),
                    "best_option": (
                        "“Bob... has anyone ever called him 'Bobby'? It suits him.”\n"
                    ),
                    "bad_option": (
                        "“This is... a lot of criminals in one room. Is this safe?”\n"
                    ),
                },
                {
                    #scene 2 Dialogue variations
"previous_choice_a_scene": (
                        "“I think this place needs more whiskey. And I’m buying.”\n\n"
                        "Tommy’s suspicious squint vanishes. A grin explodes across his face.\n\n"
                        "“Music!” he shouts. “Sweet poetry! I knew I liked him, Boss—man’s got priorities!”\n\n"
                        "He holsters his bat and throws an arm around you. \n“Family! Whiskey is one of our four pillars. \nFamily, food, whiskey, adventure. You just nailed number three!”\n\n"
                        "Reia lifts a brow, amused. \n“Bribing the guard. Clever. Just don’t keep up with him—Tommy drinks rubbing alcohol if it’s free.”\n\n"
                        "“Nonsense!” Tommy barks, hauling out a dusty bottle. \n“Feast! Sit, friend. I’ll tell you how I once took out a man with a ham sandwich.”\n\n"
                        "Before you can escape, he clears the table and slams down a deck of cards.\n\n"
                        "“Texas Hold’em. No limit! But we don’t play for money. Boring.” \nHe grins, eyes gleaming. “We play for secrets.”\n\n"
                        "Reia settles across from you, too confident, shuffling chips that definitely aren’t legal tender.\n\n"
                        "“You win a hand,” Tommy explains, dealing with drunken precision, “you get to ask the Boss a question. \nShe must answer. She wins? She questions you. And if I win…” \nHe taps his pistols. “You drink the house special.”\n\n"
                        "Reia picks up her cards, eyes teasing over the top of them.\n\n"
                        "“I’m an open book, darlin’,” she purrs.\n\n"
                        "“Question is—are you worth reading? Or should I keep this cover closed?”\n\n"
                        
                    ),
                    "previous_choice_b_scene": (
                        "“Bob… has anyone ever called him Bobby? It suits him\n\n"
                        "Silence slams into the room. Cards stop mid-deal. Johnny freezes. \nTommy stares at you, then at the giant man in the corner, then at his bat.\n\n"
                        "“Bobby…” he whispers, like you’ve revealed some forbidden prophecy. “Bob. Bobby.”\n\n"
                        "He smacks his forehead so hard his beret tilts.\n\n"
                        "“Saints preserve us—the kid’s a genius! Bobby! It rhymes with Robbie! \nIt completes the pattern!”\n\n"
                        "The huge man in the corner pauses mid-sandwich, considers it deeply, \nthen slowly gives you a solemn thumbs-up.\n\n"
                        "Tommy throws an arm around you like he’s claiming a long-lost brother. \n“You’re family now! \nBonnie, get this man a chair! He has christened our brother!”\n\n"
                        "__\n\n"
                        "But family or not, Tommy slams a deck of cards onto the table.\n\n"
                        "“Texas Hold’em! No limit!” he declares. \n“And we don’t play for money. Money is boring. We play for secrets.”\n\n"
                        "Reia sits across from you, amused, shuffling what looks suspiciously like gold coins.\n\n"
                        "“You win a hand,” Tommy explains, dealing with drunken precision, “you get to ask the Boss a question. \nShe must answer. She wins? She questions you. And if I win…” \nHe taps his pistols. “You drink the house special.”\n\n"
                        "Reia picks up her cards, eyes teasing over the top of them.\n\n"
                        "“I’m an open book, darlin’,” she purrs.\n\n"
                        "“Question is—are you worth reading? Or should I keep this cover closed?”\n\n"
                    ),
                    "previous_choice_c_scene": (
                        "“This is… a lot of criminals in one room. Is this safe?”\n\n"
                        "The conversation dies instantly. Cards freeze mid-air. Laughter dissolves like smoke. \nTommy’s smile stays on his face, but it stops being friendly. It becomes teeth.\n\n"
                        "“Criminals?” he repeats quietly. \nThe baseball bat groans in his grip as he lowers it. “That’s an awfully rude word, pal. \nWe prefer entrepreneurs of violence. Maybe aggressive problem solvers.”\n\n"
                        "He steps into your space and jabs a surprisingly strong finger into your chest.\n\n"
                        "“And as for safe? You’re standing next to Reia Nightingale. That means this is the safest place on earth…” \nHis grin widens, dark and delighted. \n“Unless you insult her family. Then it’s the most dangerous.”\n\n"
                        "Reia pushes off the wall with a slow, unimpressed sigh.\n“Down, Tommy,” she says. It’s not protective—\nmore like she’s scolding a dog that keeps chewing the furniture.\n\n"
                        "She turns to you with a look that’s half boredom, half disappointment. \n“Read the room, sweetheart. These people would take bullets for me. Try not to spit in their faces—\notherwise I might let Tommy use you as a warm-up swing.”\n\n"
                        "Tommy scoffs and clears a space at the big table, sweeping cards, coins, and two alarmingly large knives onto the floor.\n\n"
                        "“Alright! Since the Boss brought a guest, we play the guest’s game. Poker. Texas Hold’em. No limit.”\n\n"
                        "He deals cards with drunken precision, eyes glittering with mischief.\n\n"
                        "“But we don’t play for money.” His grin grows wider, wicked. “Money’s boring. We play for secrets.\n\n"
                        "Reia slides into her seat across from you, shuffling a stack of chips that look far too heavy to be plastic.\n\n"
                        "She lifts her cards, eyes meeting yours over the rim, like the start of a duel.\n\n"
                        "“The rules are simple,” Tommy says. \n“You win? You get to ask the Boss a question—and she has to answer. She wins? She asks you one. And if I win…”\n\n"
                        "He taps one of his twin pistols like a gentleman tapping a tea cup.\n\n"
                        "“…you drink the House Special.”\n\n"
                        "Reia smirks, voice smooth enough to cut with.\n\n"
                        "“I’m an open book, darlin’.” She leans back, dangerous and amused. \n“Question is… are you worth reading? Or is this story better left closed?”\n\n"
                    ),
                    "good_option": (
                        "“I'm not much of a gambler. Can't we just play Go Fish?”\n\n"
                    ),
                    "best_option": (
                        "“Deal me in. I Have nothing to hide.”\n\n"
                    ),
                    "bad_option": (
                        "“Secrets? That sounds dangerous. Let's make it interesting.”\n\n"
                    ),
                },
                {
                    # Scene 3 Dialogue variations
                    "previous_choice_a_scene": (
                        "The room fell silent for a moment, Tommy and the rest of the family staring at one another—\,before erupting into laughter. Even Bobby, the usually solemn giant in the back, couldn’t help but chuckle.\n\n"
                        "“Go Fish? You’ve got your dignity on the line here, and you wanna play a game even little baby Molly could play?”\n\n"
                        "Tommy pointed toward the toddler crawling on the pink mat behind him, chewing on a plastic doll. \nShe was completely unaware of the chaos—or why the entire family was laughing.\n\n"
                        "You exhaled hard, rubbing your face. Your eyes drifted back to Reia. She wasn’t laughing at you, not exactly. \nShe smiled—amused, entertained by the way your brain worked.\n\n"
                        "“Y’know what,” she said, grinning wider, “I’m down. Let’s play some Go Fish.”\n\n"
                        "“What the—are you freakin’ kidding me, Reia? Who bets on some bozo’s game like Go Fish?”\n\n"
                        "She dragged her chair right in front of you, leaning in with her head resting on her hand.\n\n"
                        "“The kind of moron you reallyyyyy wanna know more about.”\n\n"
                        "She winked. \nBobby and Johnny shrugged and sat beside her. \nTommy huffed, grabbed the deck, and dealt cards until the table was buried under piles. \nBy the time you sorted your hand, everybody else was struggling—\nphysically juggling stacks just to see what they had.\n\n"
                        "You caught Reia’s face: eyebrows furrowed, jaw tense with determination, eyes dead-set on not losing track of her cards. \nThose eyes met yours. \nYou looked away, embarrassed—only to hear her voice.\n\n"
                        "“You think this is real funny, don’t you? Better get ready. I’m making you spill all kinds of embarrassing secrets when I win.”\n\n"
                        
                    ),
                    "previous_choice_b_scene": (
                        "“Deal me in. I have nothing to hide.”\n\n"
                        "Reia raises an eyebrow, a flicker of genuine intrigue passing through her dark eyes. \nShe leans back, crossing her arms, her gaze dissecting you.\n\n"
                        "“Nothing to hide?” she repeats, her voice dropping an octave, smooth and challenging. \n“That either makes you a saint, or the best liar I’ve ever met. \nAnd considering I pay Tommy to lie for a living, that’s a high bar.”\n\n"
                        "“I resent that!” Tommy shouts, though he looks proud. “I lie for free! The violence is what I charge for!”\n\n"
                        "Tommy slams his hand on the table, making the chips jump.\n\n"
                        "“I like him, Boss! He’s got stones! Or he’s bluffing. And I love a good bluff!”\n\n"
                        "He deals the cards so fast they blur, the paper snapping against the wood.\n\n"
                        "“Remember the stakes,” \nTommy warns, pointing a calloused finger at you before gesturing to a mason jar filled with a liquid that looks suspiciously like gasoline. \n“Truth… or the House Special. And trust me, the Special fights back.”\n\n"
                        "Reia picks up her hand, fanning the cards out slowly. She peeks over the edge of them, her smirk sharp enough to cut.\n\n"
                        "“Let’s see if you can keep that poker face when the heat is on, darlin’. Your move.”\n\n"
                    ),
                    "previous_choice_c_scene": (
                        "“Secrets? That sounds dangerous.”\n\n"
                        "Reia leans forward, resting her chin on her laced fingers. \nThe gold chips clink softly under her elbows. \nThe playful glint in her eyes sharpens into something magnetic.\n\n"
                        "“Dangerous is just another word for fun, darlin’,” she purrs. \n“Unless you’re scared I’ll find out something you don’t want me to know? Like… you sleep with a nightlight?\nOr you actually enjoyed the carousel?”\n\n"
                        "She tilts her head, daring you to back down.\n\n"
                        "Tommy snorts, uncorking a fresh bottle of whiskey with his teeth and spitting the cork onto the floor.\n\n"
                        "“Danger? Kid, I once played poker with a live grenade as the dealer button. That was dangerous,” \nTommy rasps, taking a swig. \n“This? This is just family bonding! Besides, if you lose, the only thing that gets hurt is your liver.”\n\n"
                        "Reia nudges a stack of chips toward you, her expression turning challenging.\n\n"
                        "“Come on,” she whispers, her voice low and inviting. \n“Live a little. Or die a little. It’s all the same rush. \nUnless you want to go sit with Bob and eat sandwiches in silence?”\n\n"
                        "You look at Bob. He slowly lifts a slice of ham in a silent toast.\n\n"
                        "You look back at Reia. She knows she has you.\n\n"
                        "“Fine,” you sigh. “Deal the cards.”\n\n"
                    ),                    
                    "good_option": (
                        "“Bring it on. But when I win, I want to know the real reason you swiped right.”\n\n"
                    ),
                    "best_option": (
                        "Stare her down with intense, dramatic focus. “Do you have any... threes?”\n\n"
                    ),
                    "bad_option": (
                        "“Wait, what kind of secrets? I didn't sign a waiver for this!”\n\n"
                    ),
                },
                {
                    # SCENE 4 Dialogue variations
                    "previous_choice_a_scene": (
                        "“Bring it on. But when I win, I want to know the real reason you swiped right.”\n\n"
                        "Reia freezes mid-shuffle. The others murmur and glance at each other like you just raised the bet without touching a chip.\n\n"
                        "Her lips curl slowly into a sly grin.\n\n"
                        "“Oh? Confident and curious.” \nShe slides you your cards carefully, like they’re evidence. \n“If you win… I’ll tell you something most people don’t get to hear.”\n\n"
                        "Tommy whistles. “Careful, kid. Some truths are loaded weapons.”\n\n"
                        "Reia taps the deck. \n“Your turn to draw, sweetheart. Don’t choke.”\n\n"
                        "Reia winked again. \n“Because someone wants answers.”\n\n"
                        "You feel eyes on you. The game’s no longer casual. It’s personal.\n\n"
                        "__\n\n"
                        "play escalates. Chip stacks shift. The air grows heavy. The stakes don’t feel financial anymore.\n\n"
                        "Reia places a single, gold chip in the center of the table. \nEvery man goes quiet.\n\n"
                        "“That,” Tommy mutters, “isn’t money.”\n\n"
                        "Reia looks at you\n\n"
                        "“If you take this pot… you get a secret. One only family hears.”\n\n"
                        "She pauses.\n\n"
                        "“But if I win… I get something from you. Something true.”\n\n"
                        "Her finger taps the chip.\n\n"
                        "“Choose wisely.”\n\n"
                        
                    ),
                    "previous_choice_b_scene": (
                        "You stare her down with theatrical intensity.\n\n"
                        "“Deal the cards.”\n\n"
                        "She deals without breaking eye contact. \nEach card hits the table like a threat.\n\n"
                        "She studies you, searching for a tell… and finds nothing.\n\n"
                        "Her voice softens, almost impressed, almost dangerous. \n“So you’re not just mouth. You’re bold.”\n\n"
                        "Tommy nods approvingly. Even the giant, Bobby, leans forward with interest.\n\n"
                        "Reia lifts her cards, still watching you. “You’ve just made this a real game.”\n\n"
                        "She’s focused on you now—so focused she forgets to hide her hand properly. \nYou catch a glimpse. It might matter. \nYou’re winning without playing a card.\n\n"
                        "__\n\n"
                        "play escalates. Chip stacks shift. The air grows heavy. The stakes don’t feel financial anymore.\n\n"
                        "Reia places a single, gold chip in the center of the table. \nEvery man goes quiet.\n\n"
                        "“That,” Tommy mutters, “isn’t money.”\n\n"
                        "Reia looks at you\n\n"
                        "“If you take this pot… you get a secret. One only family hears.”\n\n"
                        "She pauses.\n\n"
                        "“But if I win… I get something from you. Something true.”\n\n"
                        "Her finger taps the chip.\n\n"
                        "“Choose wisely.”\n\n"
                    ),
                    "previous_choice_c_scene": (
                        "“Wait, what kind of secrets? I didn’t sign a waiver for this!”\n\n"
                        "The table groans. Tommy slaps his forehead. Bobby facepalms so hard the table shakes.\n\n"
                        "Reia just laughs. Not cute laughter—mocking, entertained, amused at your fear.\n\n"
                        "“Oh relax. You’re not being interrogated. Unless you want to be.” \nShe flicks a card at you, careless, borderline dismissive.\n\n"
                        "Tommy shoves a stack of chips your way. \n“Kid, you’re already in the game. Asking about waivers is how you lose the game.”\n\n"
                        "Reia leans back, unimpressed.\n\n"
                        "“Your move, paperwork prince.”\n\n"
                        "You sit lower in your chair. The game didn’t start, and you’re already behind.\n\n"
                        "__\n\n"
                        "play escalates. Chip stacks shift. The air grows heavy. The stakes don’t feel financial anymore.\n\n"
                        "Reia places a single, gold chip in the center of the table. \nEvery man goes quiet.\n\n"
                        "“That,” Tommy mutters, “isn’t money.”\n\n"
                        "Reia looks at you\n\n"
                        "“If you take this pot… you get a secret. One only family hears.”\n\n"
                        "She pauses.\n\n"
                        "“But if I win… I get something from you. Something true.”\n\n"
                        "Her finger taps the chip.\n\n"
                        "“Choose wisely.”\n\n"
                    ),
                    "good_option": (
                        "““Deal me in. I don’t lose to half-truths.””\n\n"
                    ),
                    "best_option": (
                        "“Push your chips forward. “Raise the stakes. Make it worth lying for.””\n\n"
                    ),
                    "bad_option": (
                        "““Can we bet something… less personal? Like chores?””\n\n"
                    ),
                },
                {
                    # SCENE 5: The Conclusion (Date 3)
                    "previous_choice_a_scene": (
                        "“Deal me in. I don’t lose to half-truths.”\n\n"
                        "Reia’s eyes sharpen. Her smirk thins into a knife-edge of focus.\n\n"
                        "“You’ve got guts,” she murmurs, sliding the deck toward you. The air thickens around the table.\n\n"
                        "You play cautiously but confidently. \nEvery glance from her is a test—every gesture a threat. \nBy the final round, you match her every move perfectly. You win.\n\n"
                        "Reia leans forward, her chest brushing yours. \n“Alright,” she says, voice low, almost a growl. \n“The truth? I swiped right because I wanted someone who could keep up. You… surprised me.”\n\n"
                        "The gold chip slides toward you, silent but powerful. Tension lingers, heavy and electric, as you realize you earned more than just the win—you earned her respect.\n\n" 
                    ),
                    "previous_choice_b_scene": (
                        "Push your chips forward. “Raise the stakes. Make it worth lying for.”\n\n"
                        "The room chills instantly. Tommy pauses. Reia’s pupils dilate. \n“Bold. Dangerous. I like it,” she whispers, almost approvingly.\n\n"
                        "The game turns brutal. Every card is an unspoken challenge. \nYour pulse spikes; her gaze pins you in place. \nAnd then, your final play—perfectly timed, audacious—wins the pot. \nNot chips. \nNot money. \nRespect.\n\n"
                        "Reia leans so close you feel her breath, intoxicating and dark.\n\n"
                        "“You think you can handle the heat,” she says, barely audible. \n“You just proved you can. Congratulations… you earned more than a victory tonight.”\n\n"
                        "The thrill of danger and the intensity between you leaves the air charged. The game is over\n—but the exhilaration lingers.\n\n"
                    ),
                    "previous_choice_c_scene": (
                        "“Can we bet something… less personal? Like chores?”\n\n"
                        "The room freezes, then bursts with tense laughter.\n\n"
                        "Reia raises an eyebrow, unimpressed.\n\n"
                        "“Coward,” she mutters, tossing the cards like they’re insignificant.\n\n"
                        "The game proceeds, but every move you make is met with subtle, calculated annoyance. \nShe wins effortlessly, stacking the chips like a warning.\n\n"
                        "“Chores?” she scoffs, leaning in close.\n\n\n"
                        "“Sweetheart, I don’t do charity. I do consequences.”\n\n\n"
                        "The victory chip slides across the table, sharp and symbolic. \nYou sit back, your pride bruised, aware that in Reia’s eyes, hesitation is punishment. \nThe stakes have been won, but the tension remains—unrelenting and bitter.\n\n"
                    ),
                },
            ],
        },
    ]

    successful_dates = 0
    total_dates = 3

    for date_num, date_flow in enumerate(date_flows, 1):
        is_successful = run_date(date_num, date_flow)
        if is_successful:
            successful_dates += 1

    print("\n==============================================================")
    print("GAME OVER - FINAL RESULTS")
    print("==============================================================")
    print(f"You had {successful_dates} successful dates out of {total_dates}.")

    if successful_dates >= 2:
        type_text("\nGOOD ENDING! - A New Beginning", 0.03)
        type_text(
            "The city hums softly around you, lights reflecting off wet streets, turning every puddle into a little mirror. \nThe night air is cool, carrying the faint smell of popcorn and rain, but it feels alive—like the world is holding its breath.\n",
            0.03,
        )
        type_text(
            "You walk beside her, side by side, and for the first time tonight, the tension eases. \nReia glances at you, her smirk softer now, more genuine. \n“You held your own,” she says, voice low, teasing but warm.\n",
            0.03,
        )
        type_text(
            "You meet her gaze, and there’s a spark in her eyes—a mix of challenge, amusement, and something unspoken. \nThe night feels like a pause, a quiet promise that this isn’t the end, just a beginning.\n",
            0.03,
        )
        type_text(
            "The streets stretch ahead, unknown and inviting. \nShe nudges your shoulder lightly. \n“Next time,” she says, “don’t think I’ll go easy on you.”\n",
            0.03,
        )
        type_text(
            "You smile, a little crooked, a little nervous—but eager. \nSomewhere between the lights, the adrenaline, and her presence, you realize: the story isn’t over. \nIt’s only just beginning.\n",
            0.03,
        )
    else:
        type_text("\nBAD ENDING - The City Swallows Your Story", 0.03)
        type_text(
            "Rain slicks the streets, black and cold, reflecting fractured neon lights. \nThe night is alive with whispers, with sirens, with footsteps that aren’t yours—but they might as well be.\n",
            0.03,
        )
        type_text(
            "You stumble. \nPain blooms, sharp and immediate. \nEvery misstep, every hesitation crashes into you at once. \nThe city doesn’t forgive weakness, and tonight, it collects its due.",
            0.03,
        )
        type_text(
            "In the blur of lights, you remember her eyes—sharp, predatory, and unyielding—the ghost of a challenge you never fully met. \nThe echo of her laughter cuts through the chaos, a final reminder that some tests never end, even as life does.",
            0.03,
        )
        type_text(
            "The streets move on. \nThe Ferris Wheel turns, indifferent, watching, mocking. \nYou are gone. \nAnd the city swallows your story, leaving only the faintest trace of what once dared to survive.",
            0.03,
        )
        print("\n==============================================================")


if __name__ == "__main__":
    main_game()