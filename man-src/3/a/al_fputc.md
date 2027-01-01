---
title: "al_fputc(3)"
name: "al_fputc"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_fputc/"
description: "al_fputc – Allegro 5 API"
---

<p>al_fputc – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
int al_fputc(ALLEGRO_FILE *f, int c)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Write a single byte to the given file. The byte written is the value of c cast to an unsigned char.</p>
<p>Parameters:</p>
<dl> 
<dt>•</dt> 
<dd>c - byte value to write</dd> 
<dt>•</dt> 
<dd>f - file to write to</dd>
</dl>
<p>Returns the written byte (cast back to an int) on success, or EOF on error.</p>
