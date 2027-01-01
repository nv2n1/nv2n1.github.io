---
title: "al_get_next_config_entry(3)"
name: "al_get_next_config_entry"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_get_next_config_entry/"
description: "al_get_next_config_entry – Allegro 5 API"
---

<p>al_get_next_config_entry – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
char const *al_get_next_config_entry(ALLEGRO_CONFIG_ENTRY **iterator)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Returns the next key for the iterator obtained by al_get_first_config_entry(3alleg5). The iterator works like the one for al_get_next_config_section(3alleg5).</p>
