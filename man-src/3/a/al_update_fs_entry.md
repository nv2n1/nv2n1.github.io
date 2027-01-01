---
title: "al_update_fs_entry(3)"
name: "al_update_fs_entry"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_update_fs_entry/"
description: "al_update_fs_entry – Allegro 5 API"
---

<p>al_update_fs_entry – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
bool al_update_fs_entry(ALLEGRO_FS_ENTRY *e)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Updates file status information for a filesystem entry. File status information is automatically updated when the entry is created, however you may update it again with this function, e.g. in case it changed.</p>
<p>Returns true on success, false on failure. Fills in errno to indicate the error.</p> <h2>SEE ALSO</h2>
<p>al_get_errno(3alleg5), al_get_fs_entry_atime(3alleg5), al_get_fs_entry_ctime(3alleg5), al_get_fs_entry_mode(3alleg5)</p>
