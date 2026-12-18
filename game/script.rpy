# CueKiln shopkeeper example. Use a fresh project, not your working game.
# Voice by Holly Daniel, CC BY 3.0. See Credits.txt for source and edits.
define config.auto_voice = "voice/{id}.wav"
define merchant = Character("Shopkeeper")

label start:
    merchant "Looking to buy something?" id shop_01
    merchant "How can I help you?" id shop_02
    merchant "Let's trade." id shop_03
    merchant "Take a look around." id shop_04

    return
