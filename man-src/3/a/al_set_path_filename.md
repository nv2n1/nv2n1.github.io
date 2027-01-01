---
title: "al_set_path_filename(3)"
name: "al_set_path_filename"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_set_path_filename/"
description: "al_set_path_filename – Allegro 5 API"
---

<p>al_set_path_filename – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
void al_set_path_filename(ALLEGRO_PATH *path, const char *filename)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Set the optional filename part of the path. The filename may be NULL, which is equivalent to setting the filename to the empty string.</p> <h2>SEE ALSO</h2>
<p>al_set_path_extension(3alleg5), al_get_path_filename(3alleg5)</p>
