---
title: "al_create_thread(3)"
name: "al_create_thread"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_create_thread/"
description: "al_create_thread – Allegro 5 API"
---

<p>al_create_thread – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
ALLEGRO_THREAD *al_create_thread(
   void *(*proc)(ALLEGRO_THREAD *thread, void *arg), void *arg)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Spawn a new thread which begins executing proc. The new thread is passed its own thread handle and the value arg.</p>
<p>Returns a pointer to the thread on success. Otherwise, returns NULL if there was an error.</p> <h2>SEE ALSO</h2>
<p>al_start_thread(3alleg5), al_join_thread(3alleg5).</p>
