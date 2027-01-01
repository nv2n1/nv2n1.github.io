---
title: "ALLEGRO_RENDER_FUNCTION(3)"
name: "allegro_render_function"
section: "3"
letter: "a"
url: "/docs/linux/man/3-allegro_render_function/"
description: "ALLEGRO_RENDER_FUNCTION – Allegro 5 API"
---

<p>ALLEGRO_RENDER_FUNCTION – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
typedef enum ALLEGRO_RENDER_FUNCTION {
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Possible functions are:</p>
<dl> 
<dt>•</dt> 
<dd>ALLEGRO_RENDER_NEVER</dd> 
<dt>•</dt> 
<dd>ALLEGRO_RENDER_ALWAYS</dd> 
<dt>•</dt> 
<dd>ALLEGRO_RENDER_LESS</dd> 
<dt>•</dt> 
<dd>ALLEGRO_RENDER_EQUAL</dd> 
<dt>•</dt> 
<dd>ALLEGRO_RENDER_LESS_EQUAL</dd> 
<dt>•</dt> 
<dd>ALLEGRO_RENDER_GREATER</dd> 
<dt>•</dt> 
<dd>ALLEGRO_RENDER_NOT_EQUAL</dd> 
<dt>•</dt> 
<dd>ALLEGRO_RENDER_GREATER_EQUAL</dd>
</dl> <h2>SINCE</h2>
<p>5.1.2</p> <h2>SEE ALSO</h2>
<p>al_set_render_state(3alleg5)</p>
