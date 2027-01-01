---
title: "al_get_first_config_section(3)"
name: "al_get_first_config_section"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_get_first_config_section/"
description: "al_get_first_config_section – Allegro 5 API"
---

<p>al_get_first_config_section – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
char const *al_get_first_config_section(ALLEGRO_CONFIG const *config,
   ALLEGRO_CONFIG_SECTION **iterator)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Returns the name of the first section in the given config file. Usually this will return an empty string for the global section, even it contains no values. The iterator parameter will receive an opaque iterator which is used by al_get_next_config_section(3alleg5) to iterate over the remaining sections.</p>
<p>The returned string and the iterator are only valid as long as no change is made to the passed ALLEGRO_CONFIG.</p> <h2>SEE ALSO</h2>
<p>al_get_next_config_section(3alleg5)</p>
