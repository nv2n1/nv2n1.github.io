---
title: "al_ustr_compare(3)"
name: "al_ustr_compare"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_ustr_compare/"
description: "al_ustr_compare – Allegro 5 API"
---

<p>al_ustr_compare – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
int al_ustr_compare(const ALLEGRO_USTR *us1, const ALLEGRO_USTR *us2)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>This function compares us1 and us2 by code point values. Returns zero if the strings are equal, a positive number if us1 comes after us2, else a negative number.</p>
<p>This does <i>not</i> take into account locale-specific sorting rules. For that you will need to use another library.</p> <h2>SEE ALSO</h2>
<p>al_ustr_ncompare(3alleg5), al_ustr_equal(3alleg5)</p>
