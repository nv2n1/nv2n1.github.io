---
title: "ALLEGRO_USTR_INFO(3)"
name: "allegro_ustr_info"
section: "3"
letter: "a"
url: "/docs/linux/man/3-allegro_ustr_info/"
description: "ALLEGRO_USTR_INFO – Allegro 5 API"
---

<p>ALLEGRO_USTR_INFO – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
typedef struct _al_tagbstring ALLEGRO_USTR_INFO;
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>A type that holds additional information for an ALLEGRO_USTR(3alleg5) that references an external memory buffer. You can convert it back to ALLEGRO_USTR(3alleg5) via al_ref_info(3alleg5).</p> <h2>SEE ALSO</h2>
<p>al_ref_cstr(3alleg5), al_ref_buffer(3alleg5), al_ref_info(3alleg5) and al_ref_ustr(3alleg5).</p>
