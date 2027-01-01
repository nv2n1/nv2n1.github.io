---
title: "al_create_path(3)"
name: "al_create_path"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_create_path/"
description: "al_create_path – Allegro 5 API"
---

<p>al_create_path – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
ALLEGRO_PATH *al_create_path(const char *str)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Create a path structure from a string. The last component, if it is followed by a directory separator and is neither “.” nor “..”, is treated as the last directory name in the path. Otherwise the last component is treated as the filename. The string may be NULL for an empty path.</p> <h2>SEE ALSO</h2>
<p>al_create_path_for_directory(3alleg5), al_destroy_path(3alleg5)</p>
