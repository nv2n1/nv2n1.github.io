---
title: "ALLEGRO_MOUSE_STATE(3)"
name: "allegro_mouse_state"
section: "3"
letter: "a"
url: "/docs/linux/man/3-allegro_mouse_state/"
description: "ALLEGRO_MOUSE_STATE – Allegro 5 API"
---

<p>ALLEGRO_MOUSE_STATE – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
typedef struct ALLEGRO_MOUSE_STATE ALLEGRO_MOUSE_STATE;
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Public fields (read only):</p>
<dl> 
<dt>•</dt> 
<dd>x - mouse x position</dd> 
<dt>•</dt> 
<dd>y - mouse y position</dd> 
<dt>•</dt> 
<dd>w, z - mouse wheel position (2D `ball')</dd> 
<dt>•</dt> 
<dd>display - the display the mouse is on (coordinates are relative to this)</dd> 
<dt>•</dt> 
<dd>buttons - mouse buttons bitfield</dd>
</dl> <p>The zeroth bit is set if the primary mouse button is held down, the first bit is set if the secondary mouse button is held down, and so on.</p> <dl> 
<dt>•</dt> 
<dd>pressure - pressure, ranging from 0.0 to 1.0</dd>
</dl> <h2>SEE ALSO</h2>
<p>al_get_mouse_state(3alleg5), al_get_mouse_state_axis(3alleg5), al_mouse_button_down(3alleg5)</p>
