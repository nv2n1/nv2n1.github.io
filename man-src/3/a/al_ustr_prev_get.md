---
title: "al_ustr_prev_get(3)"
name: "al_ustr_prev_get"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_ustr_prev_get/"
description: "al_ustr_prev_get – Allegro 5 API"
---

<p>al_ustr_prev_get – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
int32_t al_ustr_prev_get(const ALLEGRO_USTR *us, int *pos)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Find the beginning of a code point before byte offset *pos, then return it. Note this performs a <i>pre-increment</i>.</p>
<p>On success returns the code point value. If pos was out of bounds (e.g. past the end of the string), return -1. On an error, such as an invalid byte sequence, return -2. As with al_ustr_prev(3alleg5), invalid byte sequences may be skipped while advancing.</p> <h2>SEE ALSO</h2>
<p>al_ustr_get_next(3alleg5)</p>
