---
title: "al_feof(3)"
name: "al_feof"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_feof/"
description: "al_feof – Allegro 5 API"
---

<p>al_feof – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
bool al_feof(ALLEGRO_FILE *f)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Returns true if the end-of-file indicator has been set on the file, i.e. we have attempted to read <i>past</i> the end of the file.</p>
<p>This does <i>not</i> return true if we simply are at the end of the file. The following code correctly reads two bytes, even when the file contains exactly two bytes:</p>
<dl> 
 
<dd> <pre>int b1 = al_fgetc(f);
int b2 = al_fgetc(f);
if (al_feof(f)) {
   /* At least one byte was unsuccessfully read. */
   report_error();
}
    </pre> </dd>
</dl> <h2>SEE ALSO</h2>
<p>al_ferror(3alleg5), al_fclearerr(3alleg5)</p>
