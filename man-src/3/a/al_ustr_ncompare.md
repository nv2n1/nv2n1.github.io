---
title: "al_ustr_ncompare(3)"
name: "al_ustr_ncompare"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_ustr_ncompare/"
description: "al_ustr_ncompare – Allegro 5 API"
---

<p>al_ustr_ncompare – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
int al_ustr_ncompare(const ALLEGRO_USTR *us1, const ALLEGRO_USTR *us2, int n)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Like al_ustr_compare(3alleg5) but only compares up to the first n code points of both strings.</p>
<p>Returns zero if the strings are equal, a positive number if us1 comes after us2, else a negative number.</p> <h2>SEE ALSO</h2>
<p>al_ustr_compare(3alleg5), al_ustr_equal(3alleg5)</p>
