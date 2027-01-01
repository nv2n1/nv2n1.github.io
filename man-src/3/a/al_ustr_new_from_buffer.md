---
title: "al_ustr_new_from_buffer(3)"
name: "al_ustr_new_from_buffer"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_ustr_new_from_buffer/"
description: "al_ustr_new_from_buffer – Allegro 5 API"
---

<p>al_ustr_new_from_buffer – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
ALLEGRO_USTR *al_ustr_new_from_buffer(const char *s, size_t size)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Create a new string containing a copy of the buffer pointed to by s of the given size in bytes. The string must eventually be freed with al_ustr_free(3alleg5).</p> <h2>SEE ALSO</h2>
<p>al_ustr_new(3alleg5)</p>
