---
title: "ALLEGRO_LINE_JOIN(3)"
name: "allegro_line_join"
section: "3"
letter: "a"
url: "/docs/linux/man/3-allegro_line_join/"
description: "ALLEGRO_LINE_JOIN – Allegro 5 API"
---

<p>ALLEGRO_LINE_JOIN – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro_primitives.h&gt;
typedef enum ALLEGRO_LINE_JOIN
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<dl> 
<dt>•</dt> 
<dd>ALLEGRO_LINE_JOIN_NONE</dd> 
<dt>•</dt> 
<dd>ALLEGRO_LINE_JOIN_BEVEL</dd> 
<dt>•</dt> 
<dd>ALLEGRO_LINE_JOIN_ROUND</dd> 
<dt>•</dt> 
<dd>ALLEGRO_LINE_JOIN_MITER [IMAGE: <i>ALLEGRO_LINE_JOIN styles</i>] <i>ALLEGRO_LINE_JOIN styles</i></dd>
</dl>
<p>See the picture for the difference.</p>
<p>The maximum miter length (relative to the line width) can be specified as parameter to the polygon functions.</p> <h2>SINCE</h2>
<p>5.1.0</p> <h2>SEE ALSO</h2>
<p>al_draw_polygon(3alleg5)</p>
