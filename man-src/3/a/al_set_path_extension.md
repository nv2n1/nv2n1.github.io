---
title: "al_set_path_extension(3)"
name: "al_set_path_extension"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_set_path_extension/"
description: "al_set_path_extension – Allegro 5 API"
---

<p>al_set_path_extension – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
bool al_set_path_extension(ALLEGRO_PATH *path, char const *extension)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Replaces the extension of the path with the given one, i.e. replaces everything from the final dot (`.') character onwards, including the dot. If the filename of the path has no extension, the given one is appended. Usually the new extension you supply should include a leading dot.</p>
<p>Returns false if the path contains no filename part, i.e. the filename part is the empty string.</p> <h2>SEE ALSO</h2>
<p>al_set_path_filename(3alleg5), al_get_path_extension(3alleg5)</p>
