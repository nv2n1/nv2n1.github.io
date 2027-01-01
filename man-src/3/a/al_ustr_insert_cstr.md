---
title: "al_ustr_insert_cstr(3)"
name: "al_ustr_insert_cstr"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_ustr_insert_cstr/"
description: "al_ustr_insert_cstr – Allegro 5 API"
---

<p>al_ustr_insert_cstr – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
bool al_ustr_insert_cstr(ALLEGRO_USTR *us, int pos, const char *s)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Like al_ustr_insert(3alleg5) but inserts a C-style string at byte offset pos.</p> <h2>SEE ALSO</h2>
<p>al_ustr_insert(3alleg5), al_ustr_insert_chr(3alleg5)</p>
