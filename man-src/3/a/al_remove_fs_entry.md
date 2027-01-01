---
title: "al_remove_fs_entry(3)"
name: "al_remove_fs_entry"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_remove_fs_entry/"
description: "al_remove_fs_entry – Allegro 5 API"
---

<p>al_remove_fs_entry – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
bool al_remove_fs_entry(ALLEGRO_FS_ENTRY *e)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Delete this filesystem entry from the filesystem. Only files and empty directories may be deleted.</p>
<p>Returns true on success, and false on failure, error is indicated in Allegro’s errno.</p> <h2>SEE ALSO</h2>
<p>al_filename_exists(3alleg5)</p>
