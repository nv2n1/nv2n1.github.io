---
title: "al_merge_config_into(3)"
name: "al_merge_config_into"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_merge_config_into/"
description: "al_merge_config_into – Allegro 5 API"
---

<p>al_merge_config_into – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
void al_merge_config_into(ALLEGRO_CONFIG *master, const ALLEGRO_CONFIG *add)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Merge one configuration structure into another. Values in configuration `add' override those in `master'. `master' is modified. Comments from `add' are not retained.</p> <h2>SEE ALSO</h2>
<p>al_merge_config(3alleg5)</p>
