---
title: "al_create_path_for_directory(3)"
name: "al_create_path_for_directory"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_create_path_for_directory/"
description: "al_create_path_for_directory – Allegro 5 API"
---

<p>al_create_path_for_directory – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
ALLEGRO_PATH *al_create_path_for_directory(const char *str)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>This is the same as al_create_path(3alleg5), but interprets the passed string as a directory path. The filename component of the returned path will always be empty.</p> <h2>SEE ALSO</h2>
<p>al_create_path(3alleg5), al_destroy_path(3alleg5)</p>
