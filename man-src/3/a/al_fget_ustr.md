---
title: "al_fget_ustr(3)"
name: "al_fget_ustr"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_fget_ustr/"
description: "al_fget_ustr – Allegro 5 API"
---

<p>al_fget_ustr – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
ALLEGRO_USTR *al_fget_ustr(ALLEGRO_FILE *f)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Read a string of bytes terminated with a newline or end-of-file. The line terminator(s), if any, are included in the returned string.</p>
<p>On success returns a pointer to a new ALLEGRO_USTR structure. This must be freed eventually with al_ustr_free(3alleg5). Returns NULL if an error occurred or if the end of file was reached without reading any bytes.</p>
<p>See al_fopen(3alleg5) about translations of end-of-line characters.</p> <h2>SEE ALSO</h2>
<p>al_fgetc(3alleg5), al_fgets(3alleg5)</p>
