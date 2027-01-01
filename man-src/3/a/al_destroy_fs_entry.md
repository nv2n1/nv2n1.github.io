---
title: "al_destroy_fs_entry(3)"
name: "al_destroy_fs_entry"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_destroy_fs_entry/"
description: "al_destroy_fs_entry – Allegro 5 API"
---

<p>al_destroy_fs_entry – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
void al_destroy_fs_entry(ALLEGRO_FS_ENTRY *fh)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Destroys a fs entry handle. The file or directory represented by it is not destroyed. If the entry was opened, it is closed before being destroyed.</p>
<p>Does nothing if passed NULL.</p>
