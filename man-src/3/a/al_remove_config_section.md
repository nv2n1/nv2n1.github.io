---
title: "al_remove_config_section(3)"
name: "al_remove_config_section"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_remove_config_section/"
description: "al_remove_config_section – Allegro 5 API"
---

<p>al_remove_config_section – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
bool al_remove_config_section(ALLEGRO_CONFIG *config, char const *section)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Remove a section of a configuration.</p>
<p>Returns true if the section was removed, or false if the section did not exist.</p> <h2>SINCE</h2>
<p>5.1.5</p>
