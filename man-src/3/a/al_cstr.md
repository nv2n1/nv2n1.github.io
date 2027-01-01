---
title: "al_cstr(3)"
name: "al_cstr"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_cstr/"
description: "al_cstr – Allegro 5 API"
---

<p>al_cstr – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
const char *al_cstr(const ALLEGRO_USTR *us)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Get a char * pointer to the data in a string. This pointer will only be valid while the ALLEGRO_USTR(3alleg5) object is not modified and not destroyed. The pointer may be passed to functions expecting C-style strings, with the following caveats:</p>
<dl> 
<dt>•</dt> 
<dd>ALLEGRO_USTRs are allowed to contain embedded NUL ('\0') bytes. That means al_ustr_size(u) and strlen(al_cstr(u)) may not agree.</dd> 
<dt>•</dt> 
<dd>An ALLEGRO_USTR may be created in such a way that it is not NUL terminated. A string which is dynamically allocated will always be NUL terminated, but a string which references the middle of another string or region of memory will <i>not</i> be NUL terminated.</dd> 
<dt>•</dt> 
<dd>If the ALLEGRO_USTR references another string, the returned C string will point into the referenced string. Again, no NUL terminator will be added to the referenced string.</dd>
</dl> <h2>SEE ALSO</h2>
<p>al_ustr_to_buffer(3alleg5), al_cstr_dup(3alleg5)</p>
