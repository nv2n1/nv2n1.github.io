---
title: "al_get_ustr_dimensions(3)"
name: "al_get_ustr_dimensions"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_get_ustr_dimensions/"
description: "al_get_ustr_dimensions – Allegro 5 API"
---

<p>al_get_ustr_dimensions – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro_font.h&gt;
void al_get_ustr_dimensions(const ALLEGRO_FONT *f,
   ALLEGRO_USTR const *ustr,
   int *bbx, int *bby, int *bbw, int *bbh)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Like al_get_text_dimensions(3alleg5), except the text is passed as an ALLEGRO_USTR instead of a NUL-terminated char array.</p> <h2>SEE ALSO</h2>
<p>al_get_text_dimensions(3alleg5)</p>
