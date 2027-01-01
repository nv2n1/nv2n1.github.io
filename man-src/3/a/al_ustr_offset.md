---
title: "al_ustr_offset(3)"
name: "al_ustr_offset"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_ustr_offset/"
description: "al_ustr_offset – Allegro 5 API"
---

<p>al_ustr_offset – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
int al_ustr_offset(const ALLEGRO_USTR *us, int index)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Return the byte offset (from the start of the string) of the code point at the specified index in the string. A zero index parameter will return the first character of the string. If index is negative, it counts backward from the end of the string, so an index of -1 will return an offset to the last code point.</p>
<p>If the index is past the end of the string, returns the offset of the end of the string.</p> <h2>SEE ALSO</h2>
<p>al_ustr_length(3alleg5)</p>
