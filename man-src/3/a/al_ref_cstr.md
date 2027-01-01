---
title: "al_ref_cstr(3)"
name: "al_ref_cstr"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_ref_cstr/"
description: "al_ref_cstr – Allegro 5 API"
---

<p>al_ref_cstr – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
const ALLEGRO_USTR *al_ref_cstr(ALLEGRO_USTR_INFO *info, const char *s)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Create a string that references the storage of a C-style string. The information about the string (e.g. its size) is stored in the structure pointed to by the info parameter. The string will not have any other storage allocated of its own, so if you allocate the info structure on the stack then no explicit “free” operation is required.</p>
<p>The string is valid until the underlying C string disappears.</p>
<p>Example:</p>
<dl> 
 
<dd> <pre>ALLEGRO_USTR_INFO info;
ALLEGRO_USTR *us = al_ref_cstr(&amp;info, &quot;my string&quot;);
    </pre> </dd>
</dl> <h2>SEE ALSO</h2>
<p>al_ref_buffer(3alleg5), al_ref_ustr(3alleg5)</p>
