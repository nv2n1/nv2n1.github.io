---
title: "al_ustr_append_cstr(3)"
name: "al_ustr_append_cstr"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_ustr_append_cstr/"
description: "al_ustr_append_cstr – Allegro 5 API"
---

<p>al_ustr_append_cstr – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
bool al_ustr_append_cstr(ALLEGRO_USTR *us, const char *s)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Append C-style string s to the end of us.</p>
<p>Returns true on success, false on error.</p> <h2>SEE ALSO</h2>
<p>al_ustr_append(3alleg5)</p>
