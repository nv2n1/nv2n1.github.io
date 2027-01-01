---
title: "al_get_new_file_interface(3)"
name: "al_get_new_file_interface"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_get_new_file_interface/"
description: "al_get_new_file_interface – Allegro 5 API"
---

<p>al_get_new_file_interface – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
const ALLEGRO_FILE_INTERFACE *al_get_new_file_interface(void)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Return a pointer to the ALLEGRO_FILE_INTERFACE(3alleg5) table in effect for the calling thread.</p> <h2>SEE ALSO</h2>
<p>al_store_state(3alleg5), al_restore_state(3alleg5).</p>
