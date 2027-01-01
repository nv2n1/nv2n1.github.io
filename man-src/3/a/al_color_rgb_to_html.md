---
title: "al_color_rgb_to_html(3)"
name: "al_color_rgb_to_html"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_color_rgb_to_html/"
description: "al_color_rgb_to_html – Allegro 5 API"
---

<p>al_color_rgb_to_html – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro_color.h&gt;
void al_color_rgb_to_html(float red, float green, float blue,
    char *string)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Create an HTML-style string representation of an ALLEGRO_COLOR(3alleg5), e.g. #00faff.</p>
<p>Parameters:</p>
<dl> 
<dt>•</dt> 
<dd>red, green, blue - The color components in the range 0..1.</dd> 
<dt>•</dt> 
<dd>string - A pointer to a buffer of at least 8 bytes, into which the result will be written (including the NUL terminator).</dd>
</dl>
<p>Example:</p>
<dl> 
 
<dd> <pre>char html[8];
al_color_rgb_to_html(1, 0, 0, html);
    </pre> </dd>
</dl>
<p>Now html will contain “#ff0000”.</p> <h2>SEE ALSO</h2>
<p>al_color_html(3alleg5), al_color_html_to_rgb(3alleg5)</p>
