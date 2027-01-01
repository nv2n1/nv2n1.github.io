---
title: "al_close_directory(3)"
name: "al_close_directory"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_close_directory/"
description: "al_close_directory – Allegro 5 API"
---

<p>al_close_directory – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
bool al_close_directory(ALLEGRO_FS_ENTRY *e)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Closes a previously opened directory entry object.</p>
<p>Returns true on success, false on failure and fills in Allegro’s errno to indicate the error.</p> <h2>SEE ALSO</h2>
<p>al_open_directory(3alleg5), al_read_directory(3alleg5)</p>
