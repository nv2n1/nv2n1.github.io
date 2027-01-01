---
title: "ALLEGRO_TOUCH_STATE(3)"
name: "allegro_touch_state"
section: "3"
letter: "a"
url: "/docs/linux/man/3-allegro_touch_state/"
description: "ALLEGRO_TOUCH_STATE – Allegro 5 API"
---

<p>ALLEGRO_TOUCH_STATE – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
typedef struct ALLEGRO_TOUCH_STATE ALLEGRO_TOUCH_STATE;
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>This is a structure that is used to hold a “snapshot” of a touch at a particular instant.</p>
<p>Public fields (read only):</p>
<dl> 
<dt>•</dt> 
<dd>id - identifier of the touch. If the touch is valid, this is positive.</dd> 
<dt>•</dt> 
<dd>x - touch x position</dd> 
<dt>•</dt> 
<dd>y - touch y position</dd> 
<dt>•</dt> 
<dd>dx - touch relative x position</dd> 
<dt>•</dt> 
<dd>dy - touch relative y position</dd> 
<dt>•</dt> 
<dd>primary - TRUE if this touch is the primary one (usually the first one).</dd> 
<dt>•</dt> 
<dd>display - The ALLEGRO_DISPLAY(3alleg5) that was touched.</dd>
</dl> <h2>SINCE</h2>
<p>5.1.0</p>
