---
title: "al_ustr_vappendf(3)"
name: "al_ustr_vappendf"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_ustr_vappendf/"
description: "al_ustr_vappendf – Allegro 5 API"
---

<p>al_ustr_vappendf – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
bool al_ustr_vappendf(ALLEGRO_USTR *us, const char *fmt, va_list ap)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Like al_ustr_appendf(3alleg5) but you pass the variable argument list directly, instead of the arguments themselves. See al_ustr_newf(3alleg5) about the “%s” and “%c” specifiers.</p>
<p>Returns true on success, false on error.</p> <h2>SEE ALSO</h2>
<p>al_ustr_appendf(3alleg5), al_ustr_append(3alleg5)</p>
