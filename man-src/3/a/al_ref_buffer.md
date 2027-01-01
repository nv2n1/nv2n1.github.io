---
title: "al_ref_buffer(3)"
name: "al_ref_buffer"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_ref_buffer/"
description: "al_ref_buffer – Allegro 5 API"
---

<p>al_ref_buffer – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
const ALLEGRO_USTR *al_ref_buffer(ALLEGRO_USTR_INFO *info, const char *s, size_t size)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Create a string that references the storage of an underlying buffer. The size of the buffer is given in bytes. You can use it to reference only part of a string or an arbitrary region of memory.</p>
<p>The string is valid while the underlying memory buffer is valid.</p> <h2>SEE ALSO</h2>
<p>al_ref_cstr(3alleg5), al_ref_ustr(3alleg5)</p>
