---
title: "al_create_fs_entry(3)"
name: "al_create_fs_entry"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_create_fs_entry/"
description: "al_create_fs_entry – Allegro 5 API"
---

<p>al_create_fs_entry – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
ALLEGRO_FS_ENTRY *al_create_fs_entry(const char *path)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Creates an ALLEGRO_FS_ENTRY(3alleg5) object pointing to path on the filesystem. `path' can be a file or a directory and must not be NULL.</p>
