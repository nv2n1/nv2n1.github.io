---
title: "al_fwrite32le(3)"
name: "al_fwrite32le"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_fwrite32le/"
description: "al_fwrite32le – Allegro 5 API"
---

<p>al_fwrite32le – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
size_t al_fwrite32le(ALLEGRO_FILE *f, int32_t l)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Writes a 32-bit word in little-endian format (LSB first).</p>
<p>Returns the number of bytes written: 4 on success, less than 4 on an error.</p> <h2>SEE ALSO</h2>
<p>al_fwrite32be(3alleg5)</p>
