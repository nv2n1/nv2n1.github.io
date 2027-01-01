---
title: "al_ustr_rfind_cstr(3)"
name: "al_ustr_rfind_cstr"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_ustr_rfind_cstr/"
description: "al_ustr_rfind_cstr – Allegro 5 API"
---

<p>al_ustr_rfind_cstr – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
int al_ustr_rfind_cstr(const ALLEGRO_USTR *haystack, int end_pos,
   const char *needle)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Like al_ustr_rfind_str(3alleg5) but takes a C-style string for needle.</p> <h2>SEE ALSO</h2>
<p>al_ustr_rfind_str(3alleg5), al_ustr_find_cstr(3alleg5)</p>
