---
title: "al_get_path_num_components(3)"
name: "al_get_path_num_components"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_get_path_num_components/"
description: "al_get_path_num_components – Allegro 5 API"
---

<p>al_get_path_num_components – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
int al_get_path_num_components(const ALLEGRO_PATH *path)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Return the number of directory components in a path.</p>
<p>The directory components do not include the final part of a path (the filename).</p> <h2>SEE ALSO</h2>
<p>al_get_path_component(3alleg5)</p>
