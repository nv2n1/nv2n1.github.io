---
title: "al_save_config_file_f(3)"
name: "al_save_config_file_f"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_save_config_file_f/"
description: "al_save_config_file_f – Allegro 5 API"
---

<p>al_save_config_file_f – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
bool al_save_config_file_f(ALLEGRO_FILE *file, const ALLEGRO_CONFIG *config)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Write out a configuration file to an already open file.</p>
<p>Returns true on success, false on error. The file remains open afterwards.</p> <h2>SEE ALSO</h2>
<p>al_save_config_file(3alleg5)</p>
