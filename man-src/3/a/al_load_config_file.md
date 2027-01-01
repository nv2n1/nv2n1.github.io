---
title: "al_load_config_file(3)"
name: "al_load_config_file"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_load_config_file/"
description: "al_load_config_file – Allegro 5 API"
---

<p>al_load_config_file – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
ALLEGRO_CONFIG *al_load_config_file(const char *filename)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Read a configuration file from disk. Returns NULL on error. The configuration structure should be destroyed with al_destroy_config(3alleg5).</p> <h2>SEE ALSO</h2>
<p>al_load_config_file_f(3alleg5), al_save_config_file(3alleg5)</p>
