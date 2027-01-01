---
title: "al_fs_entry_exists(3)"
name: "al_fs_entry_exists"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_fs_entry_exists/"
description: "al_fs_entry_exists – Allegro 5 API"
---

<p>al_fs_entry_exists – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
bool al_fs_entry_exists(ALLEGRO_FS_ENTRY *e)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Check if the given entry exists on in the filesystem. Returns true if it does exist or false if it doesn’t exist, or an error occurred. Error is indicated in Allegro’s errno.</p> <h2>SEE ALSO</h2>
<p>al_filename_exists(3alleg5)</p>
