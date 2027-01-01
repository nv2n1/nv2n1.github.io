---
title: "al_destroy_mutex(3)"
name: "al_destroy_mutex"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_destroy_mutex/"
description: "al_destroy_mutex – Allegro 5 API"
---

<p>al_destroy_mutex – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
void al_destroy_mutex(ALLEGRO_MUTEX *mutex)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Free the resources used by the mutex. The mutex should be unlocked. Destroying a locked mutex results in undefined behaviour.</p>
<p>Does nothing if mutex is NULL.</p>
