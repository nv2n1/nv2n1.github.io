---
title: "al_create_mutex(3)"
name: "al_create_mutex"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_create_mutex/"
description: "al_create_mutex – Allegro 5 API"
---

<p>al_create_mutex – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
ALLEGRO_MUTEX *al_create_mutex(void)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Create the mutex object (a mutual exclusion device). The mutex may or may not support “recursive” locking.</p>
<p>Returns the mutex on success or NULL on error.</p> <h2>SEE ALSO</h2>
<p>al_create_mutex_recursive(3alleg5).</p>
