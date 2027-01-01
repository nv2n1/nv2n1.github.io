---
title: "al_ustr_encode_utf16(3)"
name: "al_ustr_encode_utf16"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_ustr_encode_utf16/"
description: "al_ustr_encode_utf16 – Allegro 5 API"
---

<p>al_ustr_encode_utf16 – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
size_t al_ustr_encode_utf16(const ALLEGRO_USTR *us, uint16_t *s,
   size_t n)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Encode the string into the given buffer, in UTF-16. Returns the number of bytes written. There are never more than n bytes written. The minimum size to encode the complete string can be queried with al_ustr_size_utf16(3alleg5). If the n parameter is smaller than that, the string will be truncated but still always 0 terminated.</p> <h2>SEE ALSO</h2>
<p>al_ustr_size_utf16(3alleg5), al_utf16_encode(3alleg5)</p>
