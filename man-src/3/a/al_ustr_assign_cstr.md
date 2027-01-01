---
title: "al_ustr_assign_cstr(3)"
name: "al_ustr_assign_cstr"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_ustr_assign_cstr/"
description: "al_ustr_assign_cstr – Allegro 5 API"
---

<p>al_ustr_assign_cstr – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
bool al_ustr_assign_cstr(ALLEGRO_USTR *us1, const char *s)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Overwrite the string us1 with the contents of the C-style string s. Returns true on success, false on error.</p> <h2>SEE ALSO</h2>
<p>al_ustr_assign_substr(3alleg5), al_ustr_assign_cstr(3alleg5)</p>
