---
title: "al_ftell(3)"
name: "al_ftell"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_ftell/"
description: "al_ftell – Allegro 5 API"
---

<p>al_ftell – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
int64_t al_ftell(ALLEGRO_FILE *f)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Returns the current position in the given file, or -1 on error. errno is set to indicate the error.</p>
<p>On some platforms this function may not support large files.</p> <h2>SEE ALSO</h2>
<p>al_fseek(3alleg5), al_get_errno(3alleg5)</p>
