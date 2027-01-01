---
title: "al_unlock_mutex(3)"
name: "al_unlock_mutex"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_unlock_mutex/"
description: "al_unlock_mutex – Allegro 5 API"
---

<p>al_unlock_mutex – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
void al_unlock_mutex(ALLEGRO_MUTEX *mutex)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Release the lock on mutex if the calling thread holds the lock on it.</p>
<p>If the calling thread doesn’t hold the lock, or if the mutex is not locked, undefined behaviour results.</p> <h2>SEE ALSO</h2>
<p>al_lock_mutex(3alleg5).</p>
