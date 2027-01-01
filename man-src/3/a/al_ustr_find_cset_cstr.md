---
title: "al_ustr_find_cset_cstr(3)"
name: "al_ustr_find_cset_cstr"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_ustr_find_cset_cstr/"
description: "al_ustr_find_cset_cstr – Allegro 5 API"
---

<p>al_ustr_find_cset_cstr – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
int al_ustr_find_cset_cstr(const ALLEGRO_USTR *us, int start_pos,
   const char *reject)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Like al_ustr_find_cset(3alleg5) but takes a C-style string for reject.</p> <h2>SEE ALSO</h2>
<p>al_ustr_find_cset(3alleg5), al_ustr_find_set_cstr(3alleg5)</p>
