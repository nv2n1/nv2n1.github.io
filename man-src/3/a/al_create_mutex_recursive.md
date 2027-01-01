---
title: "al_create_mutex_recursive(3)"
name: "al_create_mutex_recursive"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_create_mutex_recursive/"
description: "al_create_mutex_recursive – Allegro 5 API"
---

<p>al_create_mutex_recursive – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
ALLEGRO_MUTEX *al_create_mutex_recursive(void)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Create the mutex object (a mutual exclusion device), with support for “recursive” locking. That is, the mutex will count the number of times it has been locked by the same thread. If the caller tries to acquire a lock on the mutex when it already holds the lock then the count is incremented. The mutex is only unlocked when the thread releases the lock on the mutex an equal number of times, i.e. the count drops down to zero.</p> <h2>SEE ALSO</h2>
<p>al_create_mutex(3alleg5).</p>
