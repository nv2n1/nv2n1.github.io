---
title: "al_fopen_interface(3)"
name: "al_fopen_interface"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_fopen_interface/"
description: "al_fopen_interface – Allegro 5 API"
---

<p>al_fopen_interface – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
ALLEGRO_FILE *al_fopen_interface(const ALLEGRO_FILE_INTERFACE *drv,
   const char *path, const char *mode)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Opens a file using the specified interface, instead of the interface set with al_set_new_file_interface(3alleg5).</p> <h2>SEE ALSO</h2>
<p>al_fopen(3alleg5)</p>
