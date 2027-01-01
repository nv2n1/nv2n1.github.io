---
title: "al_create_file_handle(3)"
name: "al_create_file_handle"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_create_file_handle/"
description: "al_create_file_handle – Allegro 5 API"
---

<p>al_create_file_handle – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
ALLEGRO_FILE *al_create_file_handle(const ALLEGRO_FILE_INTERFACE *drv,
   void *userdata)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Creates an empty, opened file handle with some abstract user data. This allows custom interfaces to extend the ALLEGRO_FILE(3alleg5) struct with their own data. You should close the handle with the standard al_fclose(3alleg5) function when you are finished with it.</p> <h2>SEE ALSO</h2>
<p>al_fopen(3alleg5), al_fclose(3alleg5), al_set_new_file_interface(3alleg5)</p>
