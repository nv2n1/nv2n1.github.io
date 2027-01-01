---
title: "al_remove_path_component(3)"
name: "al_remove_path_component"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_remove_path_component/"
description: "al_remove_path_component – Allegro 5 API"
---

<p>al_remove_path_component – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
void al_remove_path_component(ALLEGRO_PATH *path, int i)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Delete the i’th directory component. If the index is negative then count from the right, i.e. -1 refers to the last path component. It is an error to pass an index which is out of bounds.</p> <h2>SEE ALSO</h2>
<p>al_insert_path_component(3alleg5), al_replace_path_component(3alleg5), al_drop_path_tail(3alleg5)</p>
