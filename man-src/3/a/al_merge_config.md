---
title: "al_merge_config(3)"
name: "al_merge_config"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_merge_config/"
description: "al_merge_config – Allegro 5 API"
---

<p>al_merge_config – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
ALLEGRO_CONFIG *al_merge_config(const ALLEGRO_CONFIG *cfg1,
    const ALLEGRO_CONFIG *cfg2)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Merge two configuration structures, and return the result as a new configuration. Values in configuration `cfg2' override those in `cfg1'. Neither of the input configuration structures are modified. Comments from `cfg2' are not retained.</p> <h2>SEE ALSO</h2>
<p>al_merge_config_into(3alleg5)</p>
