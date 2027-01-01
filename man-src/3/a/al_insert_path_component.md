---
title: "al_insert_path_component(3)"
name: "al_insert_path_component"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_insert_path_component/"
description: "al_insert_path_component – Allegro 5 API"
---

<p>al_insert_path_component – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
void al_insert_path_component(ALLEGRO_PATH *path, int i, const char *s)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Insert a directory component at index i. If the index is negative then count from the right, i.e. -1 refers to the last path component.</p>
<p>It is an error to pass an index i which is not within these bounds: 0 &lt;= i &lt;= al_get_path_num_components(path).</p> <h2>SEE ALSO</h2>
<p>al_append_path_component(3alleg5), al_replace_path_component(3alleg5), al_remove_path_component(3alleg5)</p>
