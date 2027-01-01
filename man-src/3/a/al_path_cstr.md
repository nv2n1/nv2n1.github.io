---
title: "al_path_cstr(3)"
name: "al_path_cstr"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_path_cstr/"
description: "al_path_cstr – Allegro 5 API"
---

<p>al_path_cstr – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
const char *al_path_cstr(const ALLEGRO_PATH *path, char delim)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Convert a path to its string representation, i.e. optional drive, followed by directory components separated by `delim', followed by an optional filename.</p>
<p>To use the current native path separator, use ALLEGRO_NATIVE_PATH_SEP for `delim'.</p>
<p>The returned pointer is valid only until the path is modified in any way, or until the path is destroyed. This returns a null-terminated string. If you need an ALLEGRO_USTR instead, use al_path_ustr(3alleg5).</p> <h2>SEE ALSO</h2>
<p>al_path_ustr(3alleg5)</p>
