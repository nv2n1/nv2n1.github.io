---
title: "al_utf16_width(3)"
name: "al_utf16_width"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_utf16_width/"
description: "al_utf16_width – Allegro 5 API"
---

<p>al_utf16_width – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
size_t al_utf16_width(int c)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Returns the number of bytes that would be occupied by the specified code point when encoded in UTF-16. This is either 2 or 4 bytes for legal code point values. Otherwise returns 0.</p> <h2>SEE ALSO</h2>
<p>al_utf16_encode(3alleg5), al_utf8_width(3alleg5)</p>
