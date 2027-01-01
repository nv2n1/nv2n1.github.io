---
title: "ALLEGRO_WRITE_MASK_FLAGS(3)"
name: "allegro_write_mask_flags"
section: "3"
letter: "a"
url: "/docs/linux/man/3-allegro_write_mask_flags/"
description: "ALLEGRO_WRITE_MASK_FLAGS – Allegro 5 API"
---

<p>ALLEGRO_WRITE_MASK_FLAGS – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
typedef enum ALLEGRO_WRITE_MASK_FLAGS {
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Each enabled bit means the corresponding value is written, a disabled bit means it is not.</p>
<dl> 
<dt>•</dt> 
<dd>ALLEGRO_MASK_RED</dd> 
<dt>•</dt> 
<dd>ALLEGRO_MASK_GREEN</dd> 
<dt>•</dt> 
<dd>ALLEGRO_MASK_BLUE</dd> 
<dt>•</dt> 
<dd>ALLEGRO_MASK_ALPHA</dd> 
<dt>•</dt> 
<dd>ALLEGRO_MASK_DEPTH</dd> 
<dt>•</dt> 
<dd>ALLEGRO_MASK_RGB - Same as RED | GREEN | BLUE.</dd> 
<dt>•</dt> 
<dd>ALLEGRO_MASK_RGBA - Same as RGB | ALPHA.</dd>
</dl> <h2>SINCE</h2>
<p>5.1.2</p> <h2>SEE ALSO</h2>
<p>al_set_render_state(3alleg5)</p>
