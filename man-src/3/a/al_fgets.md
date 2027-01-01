---
title: "al_fgets(3)"
name: "al_fgets"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_fgets/"
description: "al_fgets – Allegro 5 API"
---

<p>al_fgets – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
char *al_fgets(ALLEGRO_FILE *f, char * const buf, size_t max)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Read a string of bytes terminated with a newline or end-of-file into the buffer given. The line terminator(s), if any, are included in the returned string. A maximum of max-1 bytes are read, with one byte being reserved for a NUL terminator.</p>
<p>Parameters:</p>
<dl> 
<dt>•</dt> 
<dd>f - file to read from</dd> 
<dt>•</dt> 
<dd>buf - buffer to fill</dd> 
<dt>•</dt> 
<dd>max - maximum size of buffer</dd>
</dl>
<p>Returns the pointer to buf on success. Returns NULL if an error occurred or if the end of file was reached without reading any bytes.</p>
<p>See al_fopen(3alleg5) about translations of end-of-line characters.</p> <h2>SEE ALSO</h2>
<p>al_fget_ustr(3alleg5)</p>
