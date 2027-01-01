---
title: "al_get_font_line_height(3)"
name: "al_get_font_line_height"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_get_font_line_height/"
description: "al_get_font_line_height – Allegro 5 API"
---

<p>al_get_font_line_height – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro_font.h&gt;
int al_get_font_line_height(const ALLEGRO_FONT *f)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Returns the usual height of a line of text in the specified font. For bitmap fonts this is simply the height of all glyph bitmaps. For truetype fonts it is whatever the font file specifies. In particular, some special glyphs may be higher than the height returned here.</p>
<p>If the X is the position you specify to draw text, the meaning of ascent and descent and the line height is like in the figure below.</p>
<dl> 
 
<dd> <pre>X------------------------
    /\         |        |
   /  \        |        |
  /____\       ascent   |
 /      \      |        |
/        \     |        height
----------------        |
               |        |
               descent  |
               |        |
-------------------------
    </pre> </dd>
</dl> <h2>SEE ALSO</h2>
<p>al_get_text_width(3alleg5), al_get_text_dimensions(3alleg5)</p>
