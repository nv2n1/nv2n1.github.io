---
title: "al_fread(3)"
name: "al_fread"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_fread/"
description: "al_fread – Allegro 5 API"
---

<p>al_fread – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
size_t al_fread(ALLEGRO_FILE *f, void *ptr, size_t size)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Read `size' bytes into the buffer pointed to by `ptr', from the given file.</p>
<p>Returns the number of bytes actually read. If an error occurs, or the end-of-file is reached, the return value is a short byte count (or zero).</p>
<p>al_fread() does not distinguish between EOF and other errors. Use al_feof(3alleg5) and al_ferror(3alleg5) to determine which occurred.</p> <h2>SEE ALSO</h2>
<p>al_fgetc(3alleg5), al_fread16be(3alleg5), al_fread16le(3alleg5), al_fread32be(3alleg5), al_fread32le(3alleg5)</p>
