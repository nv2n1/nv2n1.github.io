---
title: "al_ustr_dup_substr(3)"
name: "al_ustr_dup_substr"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_ustr_dup_substr/"
description: "al_ustr_dup_substr – Allegro 5 API"
---

<p>al_ustr_dup_substr – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
ALLEGRO_USTR *al_ustr_dup_substr(const ALLEGRO_USTR *us, int start_pos,
   int end_pos)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Return a new copy of a string, containing its contents in the byte interval [start_pos, end_pos). The new string will be NUL terminated and will need to be freed with al_ustr_free(3alleg5).</p>
<p>If necessary, use al_ustr_offset(3alleg5) to find the byte offsets for a given code point that you are interested in.</p> <h2>SEE ALSO</h2>
<p>al_ustr_dup(3alleg5), al_ustr_free(3alleg5)</p>
