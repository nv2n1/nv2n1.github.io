---
title: "al_fflush(3)"
name: "al_fflush"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_fflush/"
description: "al_fflush – Allegro 5 API"
---

<p>al_fflush – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
bool al_fflush(ALLEGRO_FILE *f)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Flush any pending writes to the given file.</p>
<p>Returns true on success, false otherwise. errno is set to indicate the error.</p> <h2>SEE ALSO</h2>
<p>al_get_errno(3alleg5)</p>
