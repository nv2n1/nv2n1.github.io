---
title: "al_ustr_newf(3)"
name: "al_ustr_newf"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_ustr_newf/"
description: "al_ustr_newf – Allegro 5 API"
---

<p>al_ustr_newf – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
ALLEGRO_USTR *al_ustr_newf(const char *fmt, ...)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Create a new string using a printf-style format string.</p>
<p><i>Notes:</i></p>
<p>The “%s” specifier takes C string arguments, not ALLEGRO_USTRs. Therefore to pass an ALLEGRO_USTR as a parameter you must use al_cstr(3alleg5), and it must be NUL terminated. If the string contains an embedded NUL byte everything from that byte onwards will be ignored.</p>
<p>The “%c” specifier outputs a single byte, not the UTF-8 encoding of a code point. Therefore it is only usable for ASCII characters (value &lt;= 127) or if you really mean to output byte values from 128–255. To insert the UTF-8 encoding of a code point, encode it into a memory buffer using al_utf8_encode(3alleg5) then use the “%s” specifier. Remember to NUL terminate the buffer.</p> <h2>SEE ALSO</h2>
<p>al_ustr_new(3alleg5), al_ustr_appendf(3alleg5)</p>
