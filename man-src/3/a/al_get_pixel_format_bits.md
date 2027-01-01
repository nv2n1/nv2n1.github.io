---
title: "al_get_pixel_format_bits(3)"
name: "al_get_pixel_format_bits"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_get_pixel_format_bits/"
description: "al_get_pixel_format_bits – Allegro 5 API"
---

<p>al_get_pixel_format_bits – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
int al_get_pixel_format_bits(int format)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Return the number of bits that a pixel of the given format occupies. For blocked pixel formats (e.g. compressed formats), this returns 0.</p> <h2>SEE ALSO</h2>
<p>ALLEGRO_PIXEL_FORMAT(3alleg5), al_get_pixel_size(3alleg5)</p>
