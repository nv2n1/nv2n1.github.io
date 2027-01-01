---
title: "al_draw_multiline_ustr(3)"
name: "al_draw_multiline_ustr"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_draw_multiline_ustr/"
description: "al_draw_multiline_ustr – Allegro 5 API"
---

<p>al_draw_multiline_ustr – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro_font.h&gt;
void al_draw_multiline_ustr(const ALLEGRO_FONT *font,
     ALLEGRO_COLOR color, float x, float y, float max_width, float line_height,
     int flags, const ALLEGRO_USTR *ustr)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Like al_draw_multiline_text(3alleg5), except the text is passed as an ALLEGRO_USTR instead of a NUL-terminated char array.</p> <h2>SINCE</h2>
<p>5.1.9</p> <h2>SEE ALSO</h2>
<p>al_draw_multiline_text(3alleg5), al_draw_multiline_textf(3alleg5), al_do_multiline_text(3alleg5)</p>
