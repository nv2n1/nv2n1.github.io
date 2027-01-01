---
title: "al_remove_filename(3)"
name: "al_remove_filename"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_remove_filename/"
description: "al_remove_filename – Allegro 5 API"
---

<p>al_remove_filename – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
bool al_remove_filename(const char *path)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Delete the given path from the filesystem, which may be a file or an empty directory. This is the same as al_remove_fs_entry(3alleg5), except it expects the path as a string.</p>
<p>Returns true on success, and false on failure. Allegro’s errno is filled in to indicate the error.</p> <h2>SEE ALSO</h2>
<p>al_remove_fs_entry(3alleg5)</p>
