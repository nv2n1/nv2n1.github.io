---
title: "al_set_physfs_file_interface(3)"
name: "al_set_physfs_file_interface"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_set_physfs_file_interface/"
description: "al_set_physfs_file_interface – Allegro 5 API"
---

<p>al_set_physfs_file_interface – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro_physfs.h&gt;
void al_set_physfs_file_interface(void)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>This function sets <i>both</i> the ALLEGRO_FILE_INTERFACE(3alleg5) and ALLEGRO_FS_INTERFACE(3alleg5) for the calling thread.</p>
<p>Subsequent calls to al_fopen(3alleg5) on the calling thread will be handled by PHYSFS_open(). Operations on the files returned by al_fopen(3alleg5) will then be performed through PhysicsFS. Calls to the Allegro filesystem functions, such as al_read_directory(3alleg5) or al_create_fs_entry(3alleg5), on the calling thread will be diverted to PhysicsFS.</p>
<p>To remember and restore another file I/O backend, you can use al_store_state(3alleg5)/al_restore_state(3alleg5).</p> <p><i>Note:</i> due to an oversight, this function differs from al_set_new_file_interface(3alleg5) and al_set_standard_file_interface(3alleg5) which only alter the current ALLEGRO_FILE_INTERFACE(3alleg5).</p> <p><i>Note:</i> PhysFS does not support the text-mode reading and writing, which means that Windows-style newlines will not be preserved.</p> <h2>SEE ALSO</h2>
<p>al_set_new_file_interface(3alleg5).</p>
