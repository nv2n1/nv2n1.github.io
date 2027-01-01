---
title: "al_set_exe_name(3)"
name: "al_set_exe_name"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_set_exe_name/"
description: "al_set_exe_name – Allegro 5 API"
---

<p>al_set_exe_name – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
void al_set_exe_name(char const *path)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>This override the executable name used by al_get_standard_path(3alleg5) for ALLEGRO_EXENAME_PATH and ALLEGRO_RESOURCES_PATH.</p>
<p>One possibility where changing this can be useful is if you use the Python wrapper. Allegro would then by default think that the system’s Python executable is the current executable - but you can set it to the .py file being executed instead.</p> <h2>SINCE</h2>
<p>5.0.6, 5.1.0</p> <h2>SEE ALSO</h2>
<p>al_get_standard_path(3alleg5)</p>
