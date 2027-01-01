---
title: "al_ferror(3)"
name: "al_ferror"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_ferror/"
description: "al_ferror – Allegro 5 API"
---

<p>al_ferror – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
int al_ferror(ALLEGRO_FILE *f)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Returns non-zero if the error indicator is set on the given file, i.e. there was some sort of previous error. The error code may be system or file interface specific.</p> <h2>SEE ALSO</h2>
<p>al_feof(3alleg5), al_fclearerr(3alleg5), al_ferrmsg(3alleg5)</p>
