---
title: "al_read_directory(3)"
name: "al_read_directory"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_read_directory/"
description: "al_read_directory – Allegro 5 API"
---

<p>al_read_directory – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
ALLEGRO_FS_ENTRY *al_read_directory(ALLEGRO_FS_ENTRY *e)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Reads the next directory item and returns a filesystem entry for it.</p>
<p>Returns NULL if there are no more entries or if an error occurs. Call al_destroy_fs_entry(3alleg5) on the returned entry when you are done with it.</p>
<p>This function will ignore any files or directories named . or .. which may exist on certain platforms and may signify the current and the parent directory.</p> <h2>SEE ALSO</h2>
<p>al_open_directory(3alleg5), al_close_directory(3alleg5)</p>
