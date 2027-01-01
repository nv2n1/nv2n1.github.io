---
title: "al_ustr_find_cset(3)"
name: "al_ustr_find_cset"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_ustr_find_cset/"
description: "al_ustr_find_cset – Allegro 5 API"
---

<p>al_ustr_find_cset – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
int al_ustr_find_cset(const ALLEGRO_USTR *us, int start_pos,
   const ALLEGRO_USTR *reject)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>This function finds the first code point in us, beginning from byte offset start_pos, that does <i>not</i> match any code point in reject. In other words it finds a code point in the complementary set of reject. Returns the byte position of that code point, if any. Otherwise returns -1.</p> <h2>SEE ALSO</h2>
<p>al_ustr_find_cset_cstr(3alleg5), al_ustr_find_set(3alleg5)</p>
