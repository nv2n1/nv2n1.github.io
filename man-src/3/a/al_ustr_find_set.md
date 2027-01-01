---
title: "al_ustr_find_set(3)"
name: "al_ustr_find_set"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_ustr_find_set/"
description: "al_ustr_find_set – Allegro 5 API"
---

<p>al_ustr_find_set – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
int al_ustr_find_set(const ALLEGRO_USTR *us, int start_pos,
   const ALLEGRO_USTR *accept)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>This function finds the first code point in us, beginning from byte offset start_pos, that matches any code point in accept. Returns the position if a code point was found. Otherwise returns -1.</p> <h2>SEE ALSO</h2>
<p>al_ustr_find_set_cstr(3alleg5), al_ustr_find_cset(3alleg5)</p>
