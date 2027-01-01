---
title: "al_ustr_append(3)"
name: "al_ustr_append"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_ustr_append/"
description: "al_ustr_append – Allegro 5 API"
---

<p>al_ustr_append – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
bool al_ustr_append(ALLEGRO_USTR *us1, const ALLEGRO_USTR *us2)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Append us2 to the end of us1.</p>
<p>Returns true on success, false on error.</p>
<p>This function can be used to append an arbitrary buffer:</p>
<dl> 
 
<dd> <pre>  ALLEGRO_USTR_INFO info;
  al_ustr_append(us, al_ref_buffer(&amp;info, buf, size));
    </pre> </dd>
</dl> <h2>SEE ALSO</h2>
<p>al_ustr_append_cstr(3alleg5), al_ustr_append_chr(3alleg5), al_ustr_appendf(3alleg5), al_ustr_vappendf(3alleg5)</p>
