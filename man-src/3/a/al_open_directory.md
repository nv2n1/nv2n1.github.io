---
title: "al_open_directory(3)"
name: "al_open_directory"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_open_directory/"
description: "al_open_directory – Allegro 5 API"
---

<p>al_open_directory – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
bool al_open_directory(ALLEGRO_FS_ENTRY *e)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Opens a directory entry object. You must call this before using al_read_directory(3alleg5) on an entry and you must call al_close_directory(3alleg5) when you no longer need it.</p>
<p>Returns true on success.</p> <h2>SEE ALSO</h2>
<p>al_read_directory(3alleg5), al_close_directory(3alleg5)</p>
