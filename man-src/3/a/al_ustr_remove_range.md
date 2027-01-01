---
title: "al_ustr_remove_range(3)"
name: "al_ustr_remove_range"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_ustr_remove_range/"
description: "al_ustr_remove_range – Allegro 5 API"
---

<p>al_ustr_remove_range – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
bool al_ustr_remove_range(ALLEGRO_USTR *us, int start_pos, int end_pos)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Remove the interval [start_pos, end_pos) from a string. start_pos and end_pos are byte offsets. Both may be past the end of the string but cannot be less than 0 (the start of the string).</p>
<p>Returns true on success, false on error.</p> <h2>SEE ALSO</h2>
<p>al_ustr_remove_chr(3alleg5), al_ustr_truncate(3alleg5)</p>
