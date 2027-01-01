---
title: "al_draw_justified_text(3)"
name: "al_draw_justified_text"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_draw_justified_text/"
description: "al_draw_justified_text – Allegro 5 API"
---

<p>al_draw_justified_text – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro_font.h&gt;
void al_draw_justified_text(const ALLEGRO_FONT *font,
   ALLEGRO_COLOR color, float x1, float x2,
   float y, float diff, int flags, const char *text)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Like al_draw_text(3alleg5), but justifies the string to the region x1-x2.</p>
<p>The diff parameter is the maximum amount of horizontal space to allow between words. If justisfying the text would exceed diff pixels, or the string contains less than two words, then the string will be drawn left aligned.</p>
<p>The flags parameter can be 0 or one of the following flags:</p>
<dl> 
<dt>•</dt> 
<dd>ALLEGRO_ALIGN_INTEGER - Draw text aligned to integer pixel positions. Since: 5.0.8, 5.1.5</dd>
</dl> <h2>SEE ALSO</h2>
<p>al_draw_justified_textf(3alleg5), al_draw_justified_ustr(3alleg5)</p>
