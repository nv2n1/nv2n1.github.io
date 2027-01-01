---
title: "al_lock_mutex(3)"
name: "al_lock_mutex"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_lock_mutex/"
description: "al_lock_mutex – Allegro 5 API"
---

<p>al_lock_mutex – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
void al_lock_mutex(ALLEGRO_MUTEX *mutex)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Acquire the lock on mutex. If the mutex is already locked by another thread, the call will block until the mutex becomes available and locked.</p>
<p>If the mutex is already locked by the calling thread, then the behaviour depends on whether the mutex was created with al_create_mutex(3alleg5) or al_create_mutex_recursive(3alleg5). In the former case, the behaviour is undefined; the most likely behaviour is deadlock. In the latter case, the count in the mutex will be incremented and the call will return immediately.</p> <h2>SEE ALSO</h2>
<p>al_unlock_mutex(3alleg5).</p>
<p><b>We don’t yet have al_mutex_trylock.</b></p>
