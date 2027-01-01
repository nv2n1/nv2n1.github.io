---
title: "al_remove_config_key(3)"
name: "al_remove_config_key"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_remove_config_key/"
description: "al_remove_config_key – Allegro 5 API"
---

<p>al_remove_config_key – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
bool al_remove_config_key(ALLEGRO_CONFIG *config, char const *section,
   char const *key)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Remove a key and its associated value in a section of a configuration.</p>
<p>Returns true if the entry was removed, or false if the entry did not exist.</p> <h2>SINCE</h2>
<p>5.1.5</p>
