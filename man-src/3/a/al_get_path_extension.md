---
title: "al_get_path_extension(3)"
name: "al_get_path_extension"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_get_path_extension/"
description: "al_get_path_extension – Allegro 5 API"
---

<p>al_get_path_extension – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
const char *al_get_path_extension(const ALLEGRO_PATH *path)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Return a pointer to the start of the extension of the filename, i.e. everything from the final dot (`.') character onwards. If no dot exists, returns an empty string.</p>
<p>The returned pointer is valid only until the filename part of the path is modified in any way, or until the path is destroyed.</p> <h2>SEE ALSO</h2>
<p>al_get_path_filename(3alleg5), al_get_path_basename(3alleg5)</p>
