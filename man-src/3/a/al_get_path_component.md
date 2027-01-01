---
title: "al_get_path_component(3)"
name: "al_get_path_component"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_get_path_component/"
description: "al_get_path_component – Allegro 5 API"
---

<p>al_get_path_component – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
const char *al_get_path_component(const ALLEGRO_PATH *path, int i)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Return the i’th directory component of a path, counting from zero. If the index is negative then count from the right, i.e. -1 refers to the last path component. It is an error to pass an index which is out of bounds.</p> <h2>SEE ALSO</h2>
<p>al_get_path_num_components(3alleg5), al_get_path_tail(3alleg5)</p>
