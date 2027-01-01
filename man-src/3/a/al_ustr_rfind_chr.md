---
title: "al_ustr_rfind_chr(3)"
name: "al_ustr_rfind_chr"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_ustr_rfind_chr/"
description: "al_ustr_rfind_chr – Allegro 5 API"
---

<p>al_ustr_rfind_chr – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
int al_ustr_rfind_chr(const ALLEGRO_USTR *us, int end_pos, int32_t c)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Search for the encoding of code point c in us backwards from byte offset end_pos (exclusive). Returns the position where it is found or -1 if it is not found.</p> <h2>SEE ALSO</h2>
<p>al_ustr_find_chr(3alleg5)</p>
