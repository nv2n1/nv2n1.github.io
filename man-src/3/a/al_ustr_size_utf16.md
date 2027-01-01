---
title: "al_ustr_size_utf16(3)"
name: "al_ustr_size_utf16"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_ustr_size_utf16/"
description: "al_ustr_size_utf16 – Allegro 5 API"
---

<p>al_ustr_size_utf16 – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
size_t al_ustr_size_utf16(const ALLEGRO_USTR *us)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Returns the number of bytes required to encode the string in UTF-16 (including the terminating 0). Usually called before al_ustr_encode_utf16(3alleg5) to determine the size of the buffer to allocate.</p> <h2>SEE ALSO</h2>
<p>al_ustr_size(3alleg5)</p>
