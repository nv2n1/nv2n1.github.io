---
title: "al_add_config_section(3)"
name: "al_add_config_section"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_add_config_section/"
description: "al_add_config_section – Allegro 5 API"
---

<p>al_add_config_section – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
void al_add_config_section(ALLEGRO_CONFIG *config, const char *name)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Add a section to a configuration structure with the given name. If the section already exists then nothing happens.</p>
