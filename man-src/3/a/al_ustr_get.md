---
title: "al_ustr_get(3)"
name: "al_ustr_get"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_ustr_get/"
description: "al_ustr_get – Allegro 5 API"
---

<p>al_ustr_get – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
int32_t al_ustr_get(const ALLEGRO_USTR *ub, int pos)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Return the code point in ub beginning at byte offset pos.</p>
<p>On success returns the code point value. If pos was out of bounds (e.g. past the end of the string), return -1. On an error, such as an invalid byte sequence, return -2.</p> <h2>SEE ALSO</h2>
<p>al_ustr_get_next(3alleg5), al_ustr_prev_get(3alleg5)</p>
