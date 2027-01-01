---
title: "al_fopen_fd(3)"
name: "al_fopen_fd"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_fopen_fd/"
description: "al_fopen_fd – Allegro 5 API"
---

<p>al_fopen_fd – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
ALLEGRO_FILE *al_fopen_fd(int fd, const char *mode)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Create an ALLEGRO_FILE(3alleg5) object that operates on an open file descriptor using stdio routines. See the documentation of fdopen() for a description of the `mode' argument.</p>
<p>Returns an ALLEGRO_FILE object on success or NULL on an error. On an error, the Allegro errno will be set and the file descriptor will not be closed.</p>
<p>The file descriptor will be closed by al_fclose(3alleg5) so you should not call close() on it.</p> <h2>SEE ALSO</h2>
<p>al_fopen(3alleg5)</p>
