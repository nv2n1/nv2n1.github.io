---
title: "al_fread16le(3)"
name: "al_fread16le"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_fread16le/"
description: "al_fread16le – Allegro 5 API"
---

<p>al_fread16le – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
int16_t al_fread16le(ALLEGRO_FILE *f)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Reads a 16-bit word in little-endian format (LSB first).</p>
<p>On success, returns the 16-bit word. On failure, returns EOF (-1). Since -1 is also a valid return value, use al_feof(3alleg5) to check if the end of the file was reached prematurely, or al_ferror(3alleg5) to check if an error occurred.</p> <h2>SEE ALSO</h2>
<p>al_fread16be(3alleg5)</p>
