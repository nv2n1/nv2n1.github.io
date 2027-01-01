---
title: "al_fungetc(3)"
name: "al_fungetc"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_fungetc/"
description: "al_fungetc – Allegro 5 API"
---

<p>al_fungetc – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
int al_fungetc(ALLEGRO_FILE *f, int c)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Ungets a single byte from a file. Pushed-back bytes are not written to the file, only made available for subsequent reads, in reverse order.</p>
<p>The number of pushbacks depends on the backend. The standard I/O backend only guarantees a single pushback; this depends on the libc implementation.</p>
<p>For backends that follow the standard behavior, the pushback buffer will be cleared after any seeking or writing; also calls to al_fseek(3alleg5) and al_ftell(3alleg5) are relative to the number of pushbacks. If a pushback causes the position to become negative, the behavior of al_fseek(3alleg5) and al_ftell(3alleg5) are undefined.</p> <h2>SEE ALSO</h2>
<p>al_fgetc(3alleg5), al_get_errno(3alleg5)</p>
