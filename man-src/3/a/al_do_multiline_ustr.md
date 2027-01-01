---
title: "al_do_multiline_ustr(3)"
name: "al_do_multiline_ustr"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_do_multiline_ustr/"
description: "al_do_multiline_ustr – Allegro 5 API"
---

<p>al_do_multiline_ustr – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro_font.h&gt;
void al_do_multiline_ustr(const ALLEGRO_FONT *font, float max_width,
   const ALLEGRO_USTR *ustr,
   bool (*cb)(int line_num, const ALLEGRO_USTR * line, void *extra),
   void *extra)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Like al_do_multiline_text(3alleg5), but using ALLEGRO_USTR instead of a NUL-terminated char array for text.</p> <h2>SINCE</h2>
<p>5.1.9</p> <h2>SEE ALSO</h2>
<p>al_draw_multiline_ustr(3alleg5)</p>
