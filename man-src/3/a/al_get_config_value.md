---
title: "al_get_config_value(3)"
name: "al_get_config_value"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_get_config_value/"
description: "al_get_config_value – Allegro 5 API"
---

<p>al_get_config_value – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
const char *al_get_config_value(const ALLEGRO_CONFIG *config,
   const char *section, const char *key)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Gets a pointer to an internal character buffer that will only remain valid as long as the ALLEGRO_CONFIG structure is not destroyed. Copy the value if you need a copy. The section can be NULL or “” for the global section. Returns NULL if the section or key do not exist.</p> <h2>SEE ALSO</h2>
<p>al_set_config_value(3alleg5)</p>
