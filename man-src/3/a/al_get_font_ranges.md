---
title: "al_get_font_ranges(3)"
name: "al_get_font_ranges"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_get_font_ranges/"
description: "al_get_font_ranges – Allegro 5 API"
---

<p>al_get_font_ranges – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro_font.h&gt;
int al_get_font_ranges(ALLEGRO_FONT *f, int ranges_count, int *ranges)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Gets information about all glyphs contained in a font, as a list of ranges. Ranges have the same format as with al_grab_font_from_bitmap(3alleg5).</p>
<p>ranges_count is the maximum number of ranges that will be returned.</p>
<p>ranges should be an array with room for ranges_count * 2 elements. The even integers are the first unicode point in a range, the odd integers the last unicode point in a range.</p>
<p>Returns the number of ranges contained in the font (even if it is bigger than ranges_count).</p> <h2>SINCE</h2>
<p>5.1.4</p> <h2>SEE ALSO</h2>
<p>al_grab_font_from_bitmap(3alleg5)</p>
