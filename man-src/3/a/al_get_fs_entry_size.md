---
title: "al_get_fs_entry_size(3)"
name: "al_get_fs_entry_size"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_get_fs_entry_size/"
description: "al_get_fs_entry_size – Allegro 5 API"
---

<p>al_get_fs_entry_size – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
off_t al_get_fs_entry_size(ALLEGRO_FS_ENTRY *e)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Returns the size, in bytes, of the given entry. May not return anything sensible for a directory entry.</p> <h2>SEE ALSO</h2>
<p>al_update_fs_entry(3alleg5)</p>
