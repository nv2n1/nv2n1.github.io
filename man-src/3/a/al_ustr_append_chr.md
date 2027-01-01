---
title: "al_ustr_append_chr(3)"
name: "al_ustr_append_chr"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_ustr_append_chr/"
description: "al_ustr_append_chr – Allegro 5 API"
---

<p>al_ustr_append_chr – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
size_t al_ustr_append_chr(ALLEGRO_USTR *us, int32_t c)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Append a code point to the end of us.</p>
<p>Returns the number of bytes added, or 0 on error.</p> <h2>SEE ALSO</h2>
<p>al_ustr_append(3alleg5)</p>
