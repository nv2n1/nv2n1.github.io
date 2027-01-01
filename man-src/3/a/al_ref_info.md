---
title: "al_ref_info(3)"
name: "al_ref_info"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_ref_info/"
description: "al_ref_info – Allegro 5 API"
---

<p>al_ref_info – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
const ALLEGRO_USTR *al_ref_info(const ALLEGRO_USTR_INFO *info)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Create a read-only string that references the storage of another ALLEGRO_USTR(3alleg5) string that has already been stored in the ALLEGRO_USTR_INFO(3alleg5) structure.</p>
<p>The string is valid until the underlying string is modified or destroyed.</p> <h2>SEE ALSO</h2>
<p>al_ref_cstr(3alleg5), al_ref_buffer(3alleg5), al_ref_ustr(3alleg5)</p>
