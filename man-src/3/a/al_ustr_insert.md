---
title: "al_ustr_insert(3)"
name: "al_ustr_insert"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_ustr_insert/"
description: "al_ustr_insert – Allegro 5 API"
---

<p>al_ustr_insert – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
bool al_ustr_insert(ALLEGRO_USTR *us1, int pos, const ALLEGRO_USTR *us2)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Insert us2 into us1 beginning at byte offset pos. pos cannot be less than 0. If pos is past the end of us1 then the space between the end of the string and pos will be padded with NUL ('\0') bytes.</p>
<p>If required, use al_ustr_offset(3alleg5) to find the byte offset for a given code point index.</p>
<p>Returns true on success, false on error.</p> <h2>SEE ALSO</h2>
<p>al_ustr_insert_cstr(3alleg5), al_ustr_insert_chr(3alleg5), al_ustr_append(3alleg5), al_ustr_offset(3alleg5)</p>
