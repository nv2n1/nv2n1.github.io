---
title: "al_path_ustr(3)"
name: "al_path_ustr"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_path_ustr/"
description: "al_path_ustr – Allegro 5 API"
---

<p>al_path_ustr – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
const ALLEGRO_USTR *al_path_ustr(const ALLEGRO_PATH *path, char delim)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Convert a path to its string representation, i.e. optional drive, followed by directory components separated by `delim', followed by an optional filename.</p>
<p>To use the current native path separator, use ALLEGRO_NATIVE_PATH_SEP for `delim'.</p>
<p>The returned pointer is valid only until the path is modified in any way, or until the path is destroyed. This returns an ALLEGRO_USTR. If you need a null-terminated string instead, use al_path_cstr(3alleg5).</p> <h2>SINCE</h2>
<p>5.2.3</p> <h2>SEE ALSO</h2>
<p>al_path_cstr(3alleg5)</p>
