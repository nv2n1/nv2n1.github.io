---
title: "al_ustr_new_from_utf16(3)"
name: "al_ustr_new_from_utf16"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_ustr_new_from_utf16/"
description: "al_ustr_new_from_utf16 – Allegro 5 API"
---

<p>al_ustr_new_from_utf16 – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
ALLEGRO_USTR *al_ustr_new_from_utf16(uint16_t const *s)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Create a new string containing a copy of the 0-terminated string s which must be encoded as UTF-16. The string must eventually be freed with al_ustr_free(3alleg5).</p> <h2>SEE ALSO</h2>
<p>al_ustr_new(3alleg5)</p>
