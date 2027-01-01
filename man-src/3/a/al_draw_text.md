---
title: "al_draw_text(3)"
name: "al_draw_text"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_draw_text/"
description: "al_draw_text – Allegro 5 API"
---

<p>al_draw_text – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro_font.h&gt;
void al_draw_text(const ALLEGRO_FONT *font,
   ALLEGRO_COLOR color, float x, float y, int flags,
   char const *text)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Writes the NUL-terminated string text onto the target bitmap at position x, y, using the specified font.</p>
<p>The flags parameter can be 0 or one of the following flags:</p>
<dl> 
<dt>•</dt> 
<dd>ALLEGRO_ALIGN_LEFT - Draw the text left-aligned (same as 0).</dd> 
<dt>•</dt> 
<dd>ALLEGRO_ALIGN_CENTRE - Draw the text centered around the given position.</dd> 
<dt>•</dt> 
<dd>ALLEGRO_ALIGN_RIGHT - Draw the text right-aligned to the given position.</dd>
</dl>
<p>It can also be combined with this flag:</p>
<dl> 
<dt>•</dt> 
<dd>ALLEGRO_ALIGN_INTEGER - Always draw text aligned to an integer pixel position. This was formerly the default behaviour. Since: 5.0.8, 5.1.4</dd>
</dl>
<p>This function does not support newline characters (\n), but you can use al_draw_multiline_text(3alleg5) for multi line text output.</p> <h2>SEE ALSO</h2>
<p>al_draw_ustr(3alleg5), al_draw_textf(3alleg5), al_draw_justified_text(3alleg5), al_draw_multiline_text(3alleg5).</p>
