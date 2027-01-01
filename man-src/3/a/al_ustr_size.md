---
title: "al_ustr_size(3)"
name: "al_ustr_size"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_ustr_size/"
description: "al_ustr_size – Allegro 5 API"
---

<p>al_ustr_size – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
size_t al_ustr_size(const ALLEGRO_USTR *us)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Return the size of the string in bytes. This is equal to the number of code points in the string if the string is empty or contains only 7-bit ASCII characters.</p> <h2>SEE ALSO</h2>
<p>al_ustr_length(3alleg5)</p>
