---
title: "al_set_keyboard_leds(3)"
name: "al_set_keyboard_leds"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_set_keyboard_leds/"
description: "al_set_keyboard_leds – Allegro 5 API"
---

<p>al_set_keyboard_leds – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
bool al_set_keyboard_leds(int leds)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Overrides the state of the keyboard LED indicators. Set leds to a combination of the keyboard modifier flags to enable the corresponding LED indicators (ALLEGRO_KEYMOD_NUMLOCK, ALLEGRO_KEYMOD_CAPSLOCK and ALLEGRO_KEYMOD_SCROLLLOCK are supported) or to -1 to return to default behavior. False is returned if the current keyboard driver cannot set LED indicators.</p> <h2>SEE ALSO</h2>
<p>al_can_set_keyboard_leds(3alleg5)</p>
