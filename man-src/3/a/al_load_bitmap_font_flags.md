---
title: "al_load_bitmap_font_flags(3)"
name: "al_load_bitmap_font_flags"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_load_bitmap_font_flags/"
description: "al_load_bitmap_font_flags – Allegro 5 API"
---

<p>al_load_bitmap_font_flags – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro_font.h&gt;
ALLEGRO_FONT *al_load_bitmap_font_flags(const char *fname, int flags)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Like al_load_bitmap_font(3alleg5) but additionally takes a flags parameter which is a bitfield containing a combination of the following:</p>
<dl> 
<dt>ALLEGRO_NO_PREMULTIPLIED_ALPHA</dt> 
<dd>The same meaning as for al_load_bitmap_flags(3alleg5).</dd>
</dl> <h2>SEE ALSO</h2>
<p>al_load_bitmap_font(3alleg5), al_load_bitmap_flags(3alleg5)</p>
