---
title: "al_ustr_find_replace_cstr(3)"
name: "al_ustr_find_replace_cstr"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_ustr_find_replace_cstr/"
description: "al_ustr_find_replace_cstr – Allegro 5 API"
---

<p>al_ustr_find_replace_cstr – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
bool al_ustr_find_replace_cstr(ALLEGRO_USTR *us, int start_pos,
   const char *find, const char *replace)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Like al_ustr_find_replace(3alleg5) but takes C-style strings for find and replace.</p>
