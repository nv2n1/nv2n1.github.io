---
title: "al_get_glyph_dimensions(3)"
name: "al_get_glyph_dimensions"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_get_glyph_dimensions/"
description: "al_get_glyph_dimensions – Allegro 5 API"
---

<p>al_get_glyph_dimensions – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro_font.h&gt;
bool al_get_glyph_dimensions(const ALLEGRO_FONT *f,
   int codepoint, int *bbx, int *bby, int *bbw, int *bbh)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Sometimes, the al_get_glyph_width(3alleg5) or al_get_glyph_advance(3alleg5) functions are not enough for exact glyph placement, so this function returns some additional information, particularly if you want to draw the font vertically.</p>
<p>The function itself returns true if the character was present in font and false if the character was not present in font.</p>
<p>Returned variables (all in pixel):</p>
<dl> 
<dt>•</dt> 
<dd>bbx, bby - Offset to upper left corner of bounding box.</dd> 
<dt>•</dt> 
<dd>bbw, bbh - Dimensions of bounding box.</dd>
</dl>
<p>These values are the same as al_get_text_dimensions(3alleg5) would return for a string of a single character equal to the glyph passed to this function. Note that glyphs may go to the left and upwards of the X, in which case x and y will have negative values.</p>
<p>If you want to draw a string verticallly, for Japanese or as a game effect, then you should leave bby + bbh space between the glyphs in the y direction for a regular placement.</p>
<p>If you want to draw a string horizontally in an extra compact way, then you should leave bbx + bbw space between the glyphs in the x direction for a compact placement.</p>
<p>In the figure below is an example of what bbx and bby may be like for a 2 glyph, and a g glyph of the same font compared to the result of al_get_glyph_width().</p>
<dl> 
 
<dd> <pre>   al_get_glyph_width()     al_get_glyph_width()
          __|___                   __|__
         /      \                 /     \
     bbx    bbw                 bbx   bbw
    &lt;--&gt;+&lt;------&gt;+           &lt;--&gt;+&lt;-----&gt;+   X baseline
    ^   |        |           ^   |       |
bby |   |        |       bby |   |       |
    v   |        |           |   |       |
    +---+--------+           |   |       |
    ^   | *****  |           |   |       |
    |   |*    ** |           v   |       |
bbh |   |    **  |       bbh +---+-------+
    |   |  **    |           ^   | ***** |
    v   |********|           |   |*     *|
    +---+--------+           |   | ***** |
                             |   |      *|
                             |   | *    *|
                             v   |  **** |
                             +---+-------+
    </pre> </dd>
</dl> <h2>SINCE</h2>
<p>5.1.12</p> <h2>SEE ALSO</h2>
<p>al_draw_glyph(3alleg5), al_get_glyph_width(3alleg5), al_get_glyph_advance(3alleg5).</p>
