---
title: "al_fclearerr(3)"
name: "al_fclearerr"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_fclearerr/"
description: "al_fclearerr – Allegro 5 API"
---

<p>al_fclearerr – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
void al_fclearerr(ALLEGRO_FILE *f)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Clear the error indicator for the given file.</p>
<p>The standard I/O backend also clears the end-of-file indicator, and other backends <i>should</i> try to do this. However, they may not if it would require too much effort (e.g. PhysicsFS backend), so your code should not rely on it if you need your code to be portable to other backends.</p> <h2>SEE ALSO</h2>
<p>al_ferror(3alleg5), al_feof(3alleg5)</p>
