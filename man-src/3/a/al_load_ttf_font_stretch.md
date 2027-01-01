---
title: "al_load_ttf_font_stretch(3)"
name: "al_load_ttf_font_stretch"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_load_ttf_font_stretch/"
description: "al_load_ttf_font_stretch – Allegro 5 API"
---

<p>al_load_ttf_font_stretch – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro_ttf.h&gt;
ALLEGRO_FONT *al_load_ttf_font_stretch(char const *filename, int w, int h,
   int flags)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Like al_load_ttf_font(3alleg5), except it takes separate width and height parameters instead of a single size parameter.</p>
<p>If the height is a positive value, and the width zero or positive, then font will be stretched according to those parameters. The width must not be negative if the height is positive.</p>
<p>As with al_load_ttf_font(3alleg5), the height may be a negative value to specify the total height in pixels. Then the width must also be a negative value, or zero.</p>
<p>Returns NULL if the height is positive while width is negative, or if the height is negative while the width is positive.</p> <h2>SINCE</h2>
<p>5.0.6, 5.1.0</p> <h2>SEE ALSO</h2>
<p>al_load_ttf_font(3alleg5), al_load_ttf_font_stretch_f(3alleg5)</p>
