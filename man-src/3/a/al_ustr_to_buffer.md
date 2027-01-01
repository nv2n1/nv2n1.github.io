---
title: "al_ustr_to_buffer(3)"
name: "al_ustr_to_buffer"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_ustr_to_buffer/"
description: "al_ustr_to_buffer – Allegro 5 API"
---

<p>al_ustr_to_buffer – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
void al_ustr_to_buffer(const ALLEGRO_USTR *us, char *buffer, int size)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Write the contents of the string into a pre-allocated buffer of the given size in bytes. The result will always be NUL terminated, so a maximum of size - 1 bytes will be copied.</p> <h2>SEE ALSO</h2>
<p>al_cstr(3alleg5), al_cstr_dup(3alleg5)</p>
