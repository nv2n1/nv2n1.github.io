---
title: "al_vfprintf(3)"
name: "al_vfprintf"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_vfprintf/"
description: "al_vfprintf – Allegro 5 API"
---

<p>al_vfprintf – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
int al_vfprintf(ALLEGRO_FILE *pfile, const char *format, va_list args)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Like al_fprintf but takes a va_list. Useful for creating your own variations of formatted printing. Returns the number of bytes written, or a negative number on error.</p> <h2>SEE ALSO</h2>
<p>al_fprintf(3alleg5)</p>
