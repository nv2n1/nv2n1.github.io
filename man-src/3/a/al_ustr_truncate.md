---
title: "al_ustr_truncate(3)"
name: "al_ustr_truncate"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_ustr_truncate/"
description: "al_ustr_truncate – Allegro 5 API"
---

<p>al_ustr_truncate – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
bool al_ustr_truncate(ALLEGRO_USTR *us, int start_pos)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Truncate a portion of a string from byte offset start_pos onwards. start_pos can be past the end of the string (has no effect) but cannot be less than 0.</p>
<p>Returns true on success, false on error.</p> <h2>SEE ALSO</h2>
<p>al_ustr_remove_range(3alleg5), al_ustr_ltrim_ws(3alleg5), al_ustr_rtrim_ws(3alleg5), al_ustr_trim_ws(3alleg5)</p>
