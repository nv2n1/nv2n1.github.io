---
title: "ALLEGRO_KEYBOARD_STATE(3)"
name: "allegro_keyboard_state"
section: "3"
letter: "a"
url: "/docs/linux/man/3-allegro_keyboard_state/"
description: "ALLEGRO_KEYBOARD_STATE – Allegro 5 API"
---

<p>ALLEGRO_KEYBOARD_STATE – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
typedef struct ALLEGRO_KEYBOARD_STATE ALLEGRO_KEYBOARD_STATE;
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>This is a structure that is used to hold a “snapshot” of a keyboard’s state at a particular instant. It contains the following publically readable fields:</p>
<dl> 
<dt>•</dt> 
<dd>display - points to the display that had keyboard focus at the time the state was saved. If no display was focused, this points to NULL.</dd>
</dl>
<p>You cannot read the state of keys directly. Use the function al_key_down(3alleg5).</p>
