---
title: "al_ustr_find_replace(3)"
name: "al_ustr_find_replace"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_ustr_find_replace/"
description: "al_ustr_find_replace – Allegro 5 API"
---

<p>al_ustr_find_replace – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
bool al_ustr_find_replace(ALLEGRO_USTR *us, int start_pos,
   const ALLEGRO_USTR *find, const ALLEGRO_USTR *replace)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Replace all occurrences of find in us with replace, beginning at byte offset start_pos. The find string must be non-empty. Returns true on success, false on error.</p> <h2>SEE ALSO</h2>
<p>al_ustr_find_replace_cstr(3alleg5)</p>
