---
title: "al_ustr_rfind_str(3)"
name: "al_ustr_rfind_str"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_ustr_rfind_str/"
description: "al_ustr_rfind_str – Allegro 5 API"
---

<p>al_ustr_rfind_str – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
int al_ustr_rfind_str(const ALLEGRO_USTR *haystack, int end_pos,
   const ALLEGRO_USTR *needle)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Find the last occurrence of string needle in haystack before byte offset end_pos (exclusive). Return the byte offset of the occurrence if it is found, otherwise return -1.</p> <h2>SEE ALSO</h2>
<p>al_ustr_rfind_cstr(3alleg5), al_ustr_find_str(3alleg5)</p>
