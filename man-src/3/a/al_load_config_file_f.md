---
title: "al_load_config_file_f(3)"
name: "al_load_config_file_f"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_load_config_file_f/"
description: "al_load_config_file_f – Allegro 5 API"
---

<p>al_load_config_file_f – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
ALLEGRO_CONFIG *al_load_config_file_f(ALLEGRO_FILE *file)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Read a configuration file from an already open file.</p>
<p>Returns NULL on error. The configuration structure should be destroyed with al_destroy_config(3alleg5). The file remains open afterwards.</p> <h2>SEE ALSO</h2>
<p>al_load_config_file(3alleg5)</p>
