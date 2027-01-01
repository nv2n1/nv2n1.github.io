---
title: "al_set_config_value(3)"
name: "al_set_config_value"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_set_config_value/"
description: "al_set_config_value – Allegro 5 API"
---

<p>al_set_config_value – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
void al_set_config_value(ALLEGRO_CONFIG *config,
   const char *section, const char *key, const char *value)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Set a value in a section of a configuration. If the section doesn’t yet exist, it will be created. If a value already existed for the given key, it will be overwritten. The section can be NULL or “” for the global section.</p>
<p>For consistency with the on-disk format of config files, any leading and trailing whitespace will be stripped from the value. If you have significant whitespace you wish to preserve, you should add your own quote characters and remove them when reading the values back in.</p> <h2>SEE ALSO</h2>
<p>al_get_config_value(3alleg5)</p>
