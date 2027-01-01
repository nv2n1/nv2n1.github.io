---
title: "al_get_first_config_entry(3)"
name: "al_get_first_config_entry"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_get_first_config_entry/"
description: "al_get_first_config_entry – Allegro 5 API"
---

<p>al_get_first_config_entry – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
char const *al_get_first_config_entry(ALLEGRO_CONFIG const *config,
   char const *section, ALLEGRO_CONFIG_ENTRY **iterator)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Returns the name of the first key in the given section in the given config or NULL if the section is empty. The iterator works like the one for al_get_first_config_section(3alleg5).</p>
<p>The returned string and the iterator are only valid as long as no change is made to the passed ALLEGRO_CONFIG(3alleg5).</p> <h2>SEE ALSO</h2>
<p>al_get_next_config_entry(3alleg5)</p>
