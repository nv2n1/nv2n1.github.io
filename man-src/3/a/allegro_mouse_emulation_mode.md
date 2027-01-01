---
title: "ALLEGRO_MOUSE_EMULATION_MODE(3)"
name: "allegro_mouse_emulation_mode"
section: "3"
letter: "a"
url: "/docs/linux/man/3-allegro_mouse_emulation_mode/"
description: "ALLEGRO_MOUSE_EMULATION_MODE – Allegro 5 API"
---

<p>ALLEGRO_MOUSE_EMULATION_MODE – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
typedef enum ALLEGRO_MOUSE_EMULATION_MODE
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Type of mouse emulation to apply.</p>
<dl> 
<dt>ALLEGRO_MOUSE_EMULATION_NONE</dt> 
<dd>Disables mouse emulation.</dd> 
<dt>ALLEGRO_MOUSE_EMULATION_TRANSPARENT</dt> 
<dd>Enables transparent mouse emulation.</dd> 
<dt>ALLEGRO_MOUSE_EMULATION_INCLUSIVE</dt> 
<dd>Enable inclusive mouse emulation.</dd> 
<dt>ALLEGRO_MOUSE_EMULATION_EXCLUSIVE</dt> 
<dd>Enables exclusive mouse emulation.</dd> 
<dt>ALLEGRO_MOUSE_EMULATION_5_0_x</dt> 
<dd>Enables mouse emulation that is backwards compatible with Allegro 5.0.x.</dd>
</dl> <h2>SINCE</h2>
<p>5.1.0</p> <p><i>[Unstable API]:</i> Seems of limited value, as touch input tends to have different semantics compared to mouse input.</p>
