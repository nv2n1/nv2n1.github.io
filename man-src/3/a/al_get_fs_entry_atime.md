---
title: "al_get_fs_entry_atime(3)"
name: "al_get_fs_entry_atime"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_get_fs_entry_atime/"
description: "al_get_fs_entry_atime – Allegro 5 API"
---

<p>al_get_fs_entry_atime – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
time_t al_get_fs_entry_atime(ALLEGRO_FS_ENTRY *e)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Returns the time in seconds since the epoch since the entry was last accessed.</p>
<p>Warning: some filesystems either don’t support this flag, or people turn it off to increase performance. It may not be valid in all circumstances.</p> <h2>SEE ALSO</h2>
<p>al_get_fs_entry_ctime(3alleg5), al_get_fs_entry_mtime(3alleg5), al_update_fs_entry(3alleg5)</p>
