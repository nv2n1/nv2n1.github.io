---
title: "al_ustr_equal(3)"
name: "al_ustr_equal"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_ustr_equal/"
description: "al_ustr_equal – Allegro 5 API"
---

<p>al_ustr_equal – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
bool al_ustr_equal(const ALLEGRO_USTR *us1, const ALLEGRO_USTR *us2)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Return true iff the two strings are equal. This function is more efficient than al_ustr_compare(3alleg5) so is preferable if ordering is not important.</p> <h2>SEE ALSO</h2>
<p>al_ustr_compare(3alleg5)</p>
