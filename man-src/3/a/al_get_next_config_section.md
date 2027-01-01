---
title: "al_get_next_config_section(3)"
name: "al_get_next_config_section"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_get_next_config_section/"
description: "al_get_next_config_section – Allegro 5 API"
---

<p>al_get_next_config_section – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
char const *al_get_next_config_section(ALLEGRO_CONFIG_SECTION **iterator)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Returns the name of the next section in the given config file or NULL if there are no more sections. The iterator must have been obtained with al_get_first_config_section(3alleg5) first.</p> <h2>SEE ALSO</h2>
<p>al_get_first_config_section(3alleg5)</p>
