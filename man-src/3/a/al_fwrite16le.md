---
title: "al_fwrite16le(3)"
name: "al_fwrite16le"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_fwrite16le/"
description: "al_fwrite16le – Allegro 5 API"
---

<p>al_fwrite16le – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
size_t al_fwrite16le(ALLEGRO_FILE *f, int16_t w)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Writes a 16-bit word in little-endian format (LSB first).</p>
<p>Returns the number of bytes written: 2 on success, less than 2 on an error.</p> <h2>SEE ALSO</h2>
<p>al_fwrite16be(3alleg5)</p>
