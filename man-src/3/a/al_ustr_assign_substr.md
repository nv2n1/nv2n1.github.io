---
title: "al_ustr_assign_substr(3)"
name: "al_ustr_assign_substr"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_ustr_assign_substr/"
description: "al_ustr_assign_substr – Allegro 5 API"
---

<p>al_ustr_assign_substr – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
bool al_ustr_assign_substr(ALLEGRO_USTR *us1, const ALLEGRO_USTR *us2,
   int start_pos, int end_pos)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Overwrite the string us1 with the contents of us2 in the byte interval [start_pos, end_pos). The end points will be clamped to the bounds of us2.</p>
<p>Usually you will first have to use al_ustr_offset(3alleg5) to find the byte offsets.</p>
<p>Returns true on success, false on error.</p> <h2>SEE ALSO</h2>
<p>al_ustr_assign(3alleg5), al_ustr_assign_cstr(3alleg5)</p>
