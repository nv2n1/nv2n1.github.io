---
title: "al_draw_line(3)"
name: "al_draw_line"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_draw_line/"
description: "al_draw_line – Allegro 5 API"
---

<p>al_draw_line – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro_primitives.h&gt;
void al_draw_line(float x1, float y1, float x2, float y2,
   ALLEGRO_COLOR color, float thickness)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Draws a line segment between two points.</p>
<p><i>Parameters:</i></p>
<dl> 
<dt>•</dt> 
<dd>x1, y1, x2, y2 - Start and end points of the line</dd> 
<dt>•</dt> 
<dd>color - Color of the line</dd> 
<dt>•</dt> 
<dd>thickness - Thickness of the line, pass &lt;= 0 to draw hairline lines</dd>
</dl> <h2>SEE ALSO</h2>
<p>al_draw_soft_line(3alleg5)</p>
