---
title: "al_ustr_replace_range(3)"
name: "al_ustr_replace_range"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_ustr_replace_range/"
description: "al_ustr_replace_range – Allegro 5 API"
---

<p>al_ustr_replace_range – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
bool al_ustr_replace_range(ALLEGRO_USTR *us1, int start_pos1, int end_pos1,
   const ALLEGRO_USTR *us2)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Replace the part of us1 in the byte interval [start_pos1, end_pos1) with the contents of us2. start_pos1 cannot be less than 0. If start_pos1 is past the end of us1 then the space between the end of the string and start_pos1 will be padded with NUL ('\0') bytes.</p>
<p>Use al_ustr_offset(3alleg5) to find the byte offsets.</p>
<p>Returns true on success, false on error.</p> <h2>SEE ALSO</h2>
<p>al_ustr_set_chr(3alleg5)</p>
