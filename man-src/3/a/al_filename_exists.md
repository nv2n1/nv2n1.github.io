---
title: "al_filename_exists(3)"
name: "al_filename_exists"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_filename_exists/"
description: "al_filename_exists – Allegro 5 API"
---

<p>al_filename_exists – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
bool al_filename_exists(const char *path)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Check if the path exists on the filesystem, without creating an ALLEGRO_FS_ENTRY(3alleg5) object explicitly.</p> <h2>SEE ALSO</h2>
<p>al_fs_entry_exists(3alleg5)</p>
