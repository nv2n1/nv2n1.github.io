---
title: "al_get_fs_entry_ctime(3)"
name: "al_get_fs_entry_ctime"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_get_fs_entry_ctime/"
description: "al_get_fs_entry_ctime – Allegro 5 API"
---

<p>al_get_fs_entry_ctime – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
time_t al_get_fs_entry_ctime(ALLEGRO_FS_ENTRY *e)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Returns the time in seconds since the epoch this entry was created on the filesystem.</p> <h2>SEE ALSO</h2>
<p>al_get_fs_entry_atime(3alleg5), al_get_fs_entry_mtime(3alleg5), al_update_fs_entry(3alleg5)</p>
