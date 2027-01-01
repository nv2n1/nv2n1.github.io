---
title: "al_ustr_dup(3)"
name: "al_ustr_dup"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_ustr_dup/"
description: "al_ustr_dup – Allegro 5 API"
---

<p>al_ustr_dup – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
ALLEGRO_USTR *al_ustr_dup(const ALLEGRO_USTR *us)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Return a duplicate copy of a string. The new string will need to be freed with al_ustr_free(3alleg5).</p> <h2>SEE ALSO</h2>
<p>al_ustr_dup_substr(3alleg5), al_ustr_free(3alleg5)</p>
