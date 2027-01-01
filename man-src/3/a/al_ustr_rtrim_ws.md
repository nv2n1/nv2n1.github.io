---
title: "al_ustr_rtrim_ws(3)"
name: "al_ustr_rtrim_ws"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_ustr_rtrim_ws/"
description: "al_ustr_rtrim_ws – Allegro 5 API"
---

<p>al_ustr_rtrim_ws – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
bool al_ustr_rtrim_ws(ALLEGRO_USTR *us)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Remove trailing (“right”) whitespace characters from a string, as defined by the C function isspace().</p>
<p>Returns true on success, or false on error.</p> <h2>SEE ALSO</h2>
<p>al_ustr_ltrim_ws(3alleg5), al_ustr_trim_ws(3alleg5)</p>
