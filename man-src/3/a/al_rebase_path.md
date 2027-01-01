---
title: "al_rebase_path(3)"
name: "al_rebase_path"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_rebase_path/"
description: "al_rebase_path – Allegro 5 API"
---

<p>al_rebase_path – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
bool al_rebase_path(const ALLEGRO_PATH *head, ALLEGRO_PATH *tail)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Concatenate two path structures, modifying the second path structure. If <i>tail</i> is an absolute path, this function does nothing. Otherwise, the drive and path components in <i>head</i> are inserted at the start of <i>tail</i>.</p>
<p>For example, if <i>head</i> is “/anchor/” and <i>tail</i> is “data/file.ext”, then after the call <i>tail</i> becomes “/anchor/data/file.ext”.</p> <h2>SEE ALSO</h2>
<p>al_join_paths(3alleg5)</p>
