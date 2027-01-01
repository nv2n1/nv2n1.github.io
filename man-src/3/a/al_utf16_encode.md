---
title: "al_utf16_encode(3)"
name: "al_utf16_encode"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_utf16_encode/"
description: "al_utf16_encode – Allegro 5 API"
---

<p>al_utf16_encode – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
size_t al_utf16_encode(uint16_t s[], int32_t c)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Encode the specified code point to UTF-16 into the buffer s. The buffer must have enough space to hold the encoding, which takes either 2 or 4 bytes. This routine will refuse to encode code points above 0x10FFFF.</p>
<p>Returns the number of bytes written, which is the same as that returned by al_utf16_width(3alleg5).</p> <h2>SEE ALSO</h2>
<p>al_utf8_encode(3alleg5), al_ustr_encode_utf16(3alleg5)</p>
