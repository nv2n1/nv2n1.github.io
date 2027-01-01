---
title: "al_join_paths(3)"
name: "al_join_paths"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_join_paths/"
description: "al_join_paths – Allegro 5 API"
---

<p>al_join_paths – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
bool al_join_paths(ALLEGRO_PATH *path, const ALLEGRO_PATH *tail)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Concatenate two path structures. The first path structure is modified. If `tail' is an absolute path, this function does nothing.</p>
<p>If `tail' is a relative path, all of its directory components will be appended to `path'. tail’s filename will also overwrite path’s filename, even if it is just the empty string.</p>
<p>Tail’s drive is ignored.</p>
<p>Returns true if `tail' was a relative path and so concatenated to `path', otherwise returns false.</p> <h2>SEE ALSO</h2>
<p>al_rebase_path(3alleg5)</p>
