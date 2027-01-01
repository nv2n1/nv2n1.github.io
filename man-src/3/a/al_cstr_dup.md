---
title: "al_cstr_dup(3)"
name: "al_cstr_dup"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_cstr_dup/"
description: "al_cstr_dup – Allegro 5 API"
---

<p>al_cstr_dup – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
char *al_cstr_dup(const ALLEGRO_USTR *us)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Create a NUL ('\0') terminated copy of the string. Any embedded NUL bytes will still be presented in the returned string. The new string must eventually be freed with al_free(3alleg5).</p>
<p>If an error occurs NULL is returned.</p> <h2>SEE ALSO</h2>
<p>al_cstr(3alleg5), al_ustr_to_buffer(3alleg5), al_free(3alleg5)</p>
