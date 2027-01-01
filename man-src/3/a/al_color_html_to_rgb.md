---
title: "al_color_html_to_rgb(3)"
name: "al_color_html_to_rgb"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_color_html_to_rgb/"
description: "al_color_html_to_rgb – Allegro 5 API"
---

<p>al_color_html_to_rgb – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro_color.h&gt;
bool al_color_html_to_rgb(char const *string,
   float *red, float *green, float *blue)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Interprets an HTML-style hex number (e.g. #00faff) as a color. The only accepted formats are “#RRGGBB” and “RRGGBB” where R, G, B are hexadecimal digits [0-9A-Fa-f].</p>
<p>Returns true on success, false on failure. On failure all components are set to zero.</p> <p><i>Note</i>: the behaviour on invalid strings is different from Allegro 5.0.x.</p> <h2>SEE ALSO</h2>
<p>al_color_html(3alleg5), al_color_rgb_to_html(3alleg5)</p>
