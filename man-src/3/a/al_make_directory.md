---
title: "al_make_directory(3)"
name: "al_make_directory"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_make_directory/"
description: "al_make_directory – Allegro 5 API"
---

<p>al_make_directory – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
bool al_make_directory(const char *path)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Creates a new directory on the filesystem. This function also creates any parent directories as needed.</p>
<p>Returns true on success (including if the directory already exists), otherwise returns false on error. Fills in Allegro’s errno to indicate the error.</p> <h2>SEE ALSO</h2>
<p>al_get_errno(3alleg5)</p>
