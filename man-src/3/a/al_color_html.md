---
title: "al_color_html(3)"
name: "al_color_html"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_color_html/"
description: "al_color_html – Allegro 5 API"
---

<p>al_color_html – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro_color.h&gt;
ALLEGRO_COLOR al_color_html(char const *string)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Interprets an HTML-style hex number (e.g. #00faff) as a color. The accepted format is the same as al_color_html_to_rgb(3alleg5).</p>
<p>Returns the interpreted color, or al_map_rgba(0, 0, 0, 0) if the string could not be parsed.</p> <p><i>Note</i>: the behaviour on invalid strings is different from Allegro 5.0.x.</p> <h2>SEE ALSO</h2>
<p>al_color_html_to_rgb(3alleg5), al_color_rgb_to_html(3alleg5)</p>
