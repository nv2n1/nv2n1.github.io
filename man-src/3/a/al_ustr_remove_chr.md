---
title: "al_ustr_remove_chr(3)"
name: "al_ustr_remove_chr"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_ustr_remove_chr/"
description: "al_ustr_remove_chr – Allegro 5 API"
---

<p>al_ustr_remove_chr – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
bool al_ustr_remove_chr(ALLEGRO_USTR *us, int pos)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Remove the code point beginning at byte offset pos. Returns true on success. If pos is out of range or pos is not the beginning of a valid code point, returns false leaving the string unmodified.</p>
<p>Use al_ustr_offset(3alleg5) to find the byte offset for a code-points offset.</p> <h2>SEE ALSO</h2>
<p>al_ustr_remove_range(3alleg5)</p>
