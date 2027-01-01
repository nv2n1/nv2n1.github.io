---
title: "al_fputs(3)"
name: "al_fputs"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_fputs/"
description: "al_fputs – Allegro 5 API"
---

<p>al_fputs – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
int al_fputs(ALLEGRO_FILE *f, char const *p)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Writes a string to file. Apart from the return value, this is equivalent to:</p>
<dl> 
 
<dd> <pre>al_fwrite(f, p, strlen(p));
    </pre> </dd>
</dl>
<p>Parameters:</p>
<dl> 
<dt>•</dt> 
<dd>f - file handle to write to</dd> 
<dt>•</dt> 
<dd>p - string to write</dd>
</dl>
<p>Returns a non-negative integer on success, EOF on error.</p>
<p>Note: depending on the stream type and the mode passed to al_fopen(3alleg5), newline characters in the string may or may not be automatically translated to native end-of-line sequences, e.g. CR/LF instead of LF.</p> <h2>SEE ALSO</h2>
<p>al_fwrite(3alleg5)</p>
