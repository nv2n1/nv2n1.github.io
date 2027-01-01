---
title: "al_open_fs_entry(3)"
name: "al_open_fs_entry"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_open_fs_entry/"
description: "al_open_fs_entry – Allegro 5 API"
---

<p>al_open_fs_entry – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
ALLEGRO_FILE *al_open_fs_entry(ALLEGRO_FS_ENTRY *e, const char *mode)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Open an ALLEGRO_FILE(3alleg5) handle to a filesystem entry, for the given access mode. This is like calling al_fopen(3alleg5) with the name of the filesystem entry, but uses the appropriate file interface, not whatever was set with the latest call to al_set_new_file_interface(3alleg5).</p>
<p>Returns the handle on success, NULL on error.</p> <h2>SEE ALSO</h2>
<p>al_fopen(3alleg5)</p>
