---
title: "al_get_text_dimensions(3)"
name: "al_get_text_dimensions"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_get_text_dimensions/"
description: "al_get_text_dimensions – Allegro 5 API"
---

<p>al_get_text_dimensions – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro_font.h&gt;
void al_get_text_dimensions(const ALLEGRO_FONT *f,
   char const *text,
   int *bbx, int *bby, int *bbw, int *bbh)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Sometimes, the al_get_text_width(3alleg5) and al_get_font_line_height(3alleg5) functions are not enough for exact text placement, so this function returns some additional information.</p>
<p>Returned variables (all in pixels):</p>
<dl> 
<dt>•</dt> 
<dd>x, y - Offset to upper left corner of bounding box.</dd> 
<dt>•</dt> 
<dd>w, h - Dimensions of bounding box.</dd>
</dl>
<p>Note that glyphs may go to the left and upwards of the X, in which case x and y will have negative values.</p> <h2>SEE ALSO</h2>
<p>al_get_text_width(3alleg5), al_get_font_line_height(3alleg5), al_get_ustr_dimensions(3alleg5)</p>
