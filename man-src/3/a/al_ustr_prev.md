---
title: "al_ustr_prev(3)"
name: "al_ustr_prev"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_ustr_prev/"
description: "al_ustr_prev – Allegro 5 API"
---

<p>al_ustr_prev – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
bool al_ustr_prev(const ALLEGRO_USTR *us, int *pos)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Find the byte offset of the previous code point in string, before *pos. *pos does not have to be at the beginning of a code point. Returns true on success, and the value pointed to by pos will be updated to the found offset. Otherwise returns false if *pos was already at the end of the string, and *pos is unmodified.</p>
<p>This function just looks for an appropriate byte; it doesn’t check if found offset is the beginning of a valid code point. If you are working with possibly invalid UTF-8 strings then it could skip over some invalid bytes.</p> <h2>SEE ALSO</h2>
<p>al_ustr_next(3alleg5)</p>
