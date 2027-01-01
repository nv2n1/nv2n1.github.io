---
title: "al_ustr_insert_chr(3)"
name: "al_ustr_insert_chr"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_ustr_insert_chr/"
description: "al_ustr_insert_chr – Allegro 5 API"
---

<p>al_ustr_insert_chr – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
size_t al_ustr_insert_chr(ALLEGRO_USTR *us, int pos, int32_t c)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Insert a code point into us beginning at byte offset pos. pos cannot be less than 0. If pos is past the end of us then the space between the end of the string and pos will be padded with NUL ('\0') bytes.</p>
<p>Returns the number of bytes inserted, or 0 on error.</p> <h2>SEE ALSO</h2>
<p>al_ustr_insert(3alleg5), al_ustr_insert_cstr(3alleg5)</p>
