---
title: "ALLEGRO_LINE_CAP(3)"
name: "allegro_line_cap"
section: "3"
letter: "a"
url: "/docs/linux/man/3-allegro_line_cap/"
description: "ALLEGRO_LINE_CAP – Allegro 5 API"
---

<p>ALLEGRO_LINE_CAP – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro_primitives.h&gt;
typedef enum ALLEGRO_LINE_CAP
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<dl> 
<dt>•</dt> 
<dd>ALLEGRO_LINE_CAP_NONE</dd> 
<dt>•</dt> 
<dd>ALLEGRO_LINE_CAP_SQUARE</dd> 
<dt>•</dt> 
<dd>ALLEGRO_LINE_CAP_ROUND</dd> 
<dt>•</dt> 
<dd>ALLEGRO_LINE_CAP_TRIANGLE</dd> 
<dt>•</dt> 
<dd>ALLEGRO_LINE_CAP_CLOSED [IMAGE: <i>ALLEGRO_LINE_CAP styles</i>] <i>ALLEGRO_LINE_CAP styles</i></dd>
</dl>
<p>See the picture for the difference.</p>
<p>ALLEGRO_LINE_CAP_CLOSED is different from the others - it causes the polygon to have no caps. (And the ALLEGRO_LINE_JOIN(3alleg5) style will determine how the vertex looks.)</p> <h2>SINCE</h2>
<p>5.1.0</p> <h2>SEE ALSO</h2>
<p>al_draw_polygon(3alleg5)</p>
