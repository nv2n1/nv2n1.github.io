---
title: "ALLEGRO_TOUCH_INPUT_STATE(3)"
name: "allegro_touch_input_state"
section: "3"
letter: "a"
url: "/docs/linux/man/3-allegro_touch_input_state/"
description: "ALLEGRO_TOUCH_INPUT_STATE – Allegro 5 API"
---

<p>ALLEGRO_TOUCH_INPUT_STATE – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
typedef struct ALLEGRO_TOUCH_INPUT_STATE ALLEGRO_TOUCH_INPUT_STATE;
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>This is a structure that holds a snapshot of all simultaneous touches at a particular instant.</p>
<p>Public fields (read only):</p>
<dl> 
<dt>•</dt> 
<dd>touches - an array of ALLEGRO_TOUCH_STATE(3alleg5)</dd>
</dl> <h2>SINCE</h2>
<p>5.1.0</p>
