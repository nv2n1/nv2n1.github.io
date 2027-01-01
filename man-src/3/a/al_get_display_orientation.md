---
title: "al_get_display_orientation(3)"
name: "al_get_display_orientation"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_get_display_orientation/"
description: "al_get_display_orientation – Allegro 5 API"
---

<p>al_get_display_orientation – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
int al_get_display_orientation(ALLEGRO_DISPLAY* display)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Return the display orientation, which can be one of the following:</p>
<dl> 
<dt>•</dt> 
<dd>ALLEGRO_DISPLAY_ORIENTATION_UNKNOWN</dd> 
<dt>•</dt> 
<dd>ALLEGRO_DISPLAY_ORIENTATION_0_DEGREES</dd> 
<dt>•</dt> 
<dd>ALLEGRO_DISPLAY_ORIENTATION_90_DEGREES</dd> 
<dt>•</dt> 
<dd>ALLEGRO_DISPLAY_ORIENTATION_180_DEGREES</dd> 
<dt>•</dt> 
<dd>ALLEGRO_DISPLAY_ORIENTATION_270_DEGREES</dd> 
<dt>•</dt> 
<dd>ALLEGRO_DISPLAY_ORIENTATION_FACE_UP</dd> 
<dt>•</dt> 
<dd>ALLEGRO_DISPLAY_ORIENTATION_FACE_DOWN</dd>
</dl> <h2>SINCE</h2>
<p>5.1.0</p>
