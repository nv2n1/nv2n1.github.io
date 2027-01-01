---
title: "al_ferrmsg(3)"
name: "al_ferrmsg"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_ferrmsg/"
description: "al_ferrmsg – Allegro 5 API"
---

<p>al_ferrmsg – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
const char *al_ferrmsg(ALLEGRO_FILE *f)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Return a message string with details about the last error that occurred on the given file handle. The returned string is empty if there was no error, or if the file interface does not provide more information.</p> <h2>SEE ALSO</h2>
<p>al_fclearerr(3alleg5), al_ferror(3alleg5)</p>
