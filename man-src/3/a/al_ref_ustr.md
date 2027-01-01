---
title: "al_ref_ustr(3)"
name: "al_ref_ustr"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_ref_ustr/"
description: "al_ref_ustr – Allegro 5 API"
---

<p>al_ref_ustr – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
const ALLEGRO_USTR *al_ref_ustr(ALLEGRO_USTR_INFO *info, const ALLEGRO_USTR *us,
   int start_pos, int end_pos)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Create a read-only string that references the storage of another ALLEGRO_USTR(3alleg5) string. The information about the string (e.g. its size) is stored in the structure pointed to by the info parameter. The new string will not have any other storage allocated of its own, so if you allocate the info structure on the stack then no explicit “free” operation is required.</p>
<p>The referenced interval is [start_pos, end_pos). Both are byte offsets.</p>
<p>The string is valid until the underlying string is modified or destroyed.</p>
<p>If you need a range of code-points instead of bytes, use al_ustr_offset(3alleg5) to find the byte offsets.</p> <h2>SEE ALSO</h2>
<p>al_ref_cstr(3alleg5), al_ref_buffer(3alleg5)</p>
