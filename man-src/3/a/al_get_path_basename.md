---
title: "al_get_path_basename(3)"
name: "al_get_path_basename"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_get_path_basename/"
description: "al_get_path_basename – Allegro 5 API"
---

<p>al_get_path_basename – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
const char *al_get_path_basename(const ALLEGRO_PATH *path)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Return the basename, i.e. filename with the extension removed. If the filename doesn’t have an extension, the whole filename is the basename. If there is no filename part then the empty string is returned.</p>
<p>The returned pointer is valid only until the filename part of the path is modified in any way, or until the path is destroyed.</p> <h2>SEE ALSO</h2>
<p>al_get_path_filename(3alleg5), al_get_path_extension(3alleg5)</p>
