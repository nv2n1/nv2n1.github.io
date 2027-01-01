---
title: "al_fwrite(3)"
name: "al_fwrite"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_fwrite/"
description: "al_fwrite – Allegro 5 API"
---

<p>al_fwrite – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
size_t al_fwrite(ALLEGRO_FILE *f, const void *ptr, size_t size)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Write `size' bytes from the buffer pointed to by `ptr' into the given file.</p>
<p>Returns the number of bytes actually written. If an error occurs, the return value is a short byte count (or zero).</p> <h2>SEE ALSO</h2>
<p>al_fputc(3alleg5), al_fputs(3alleg5), al_fwrite16be(3alleg5), al_fwrite16le(3alleg5), al_fwrite32be(3alleg5), al_fwrite32le(3alleg5)</p>
