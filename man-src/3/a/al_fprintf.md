---
title: "al_fprintf(3)"
name: "al_fprintf"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_fprintf/"
description: "al_fprintf – Allegro 5 API"
---

<p>al_fprintf – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
int al_fprintf(ALLEGRO_FILE *pfile, const char *format, ...)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Writes to a file with stdio “printf”-like formatting. Returns the number of bytes written, or a negative number on error.</p> <h2>SEE ALSO</h2>
<p>al_vfprintf(3alleg5)</p>
