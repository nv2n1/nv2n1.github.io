---
title: "al_ustr_set_chr(3)"
name: "al_ustr_set_chr"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_ustr_set_chr/"
description: "al_ustr_set_chr – Allegro 5 API"
---

<p>al_ustr_set_chr – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
size_t al_ustr_set_chr(ALLEGRO_USTR *us, int start_pos, int32_t c)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Replace the code point beginning at byte offset start_pos with c. start_pos cannot be less than 0. If start_pos is past the end of us then the space between the end of the string and start_pos will be padded with NUL ('\0') bytes. If start_pos is not the start of a valid code point, that is an error and the string will be unmodified.</p>
<p>On success, returns the number of bytes written, i.e. the offset to the following code point. On error, returns 0.</p> <h2>SEE ALSO</h2>
<p>al_ustr_replace_range(3alleg5)</p>
