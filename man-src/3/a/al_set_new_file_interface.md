---
title: "al_set_new_file_interface(3)"
name: "al_set_new_file_interface"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_set_new_file_interface/"
description: "al_set_new_file_interface – Allegro 5 API"
---

<p>al_set_new_file_interface – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
void al_set_new_file_interface(const ALLEGRO_FILE_INTERFACE *file_interface)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Set the ALLEGRO_FILE_INTERFACE(3alleg5) table for the calling thread. This will change the handler for later calls to al_fopen(3alleg5).</p> <h2>SEE ALSO</h2>
<p>al_set_standard_file_interface(3alleg5), al_store_state(3alleg5), al_restore_state(3alleg5).</p>
