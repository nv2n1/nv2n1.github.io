---
title: "al_ustr_new(3)"
name: "al_ustr_new"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_ustr_new/"
description: "al_ustr_new – Allegro 5 API"
---

<p>al_ustr_new – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
ALLEGRO_USTR *al_ustr_new(const char *s)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Create a new string containing a copy of the C-style string s. The string must eventually be freed with al_ustr_free(3alleg5).</p> <h2>SEE ALSO</h2>
<p>al_ustr_new_from_buffer(3alleg5), al_ustr_newf(3alleg5), al_ustr_dup(3alleg5), al_ustr_new_from_utf16(3alleg5)</p>
