---
title: "al_create_thread_with_stacksize(3)"
name: "al_create_thread_with_stacksize"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_create_thread_with_stacksize/"
description: "al_create_thread_with_stacksize – Allegro 5 API"
---

<p>al_create_thread_with_stacksize – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
ALLEGRO_THREAD *al_create_thread_with_stacksize(
   void *(*proc)(ALLEGRO_THREAD *thread, void *arg), void *arg, size_t stacksize)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Spawn a new thread with the give stacksize in bytes which begins executing proc. The new thread is passed its own thread handle and the value arg.</p>
<p>Returns a pointer to the thread on success. Otherwise, returns NULL if there was an error.</p> <h2>SINCE</h2>
<p>5.2.5</p> <p><i>[Unstable API]:</i> New API, may want a better way to specify thread options.</p> <h2>SEE ALSO</h2>
<p>al_start_thread(3alleg5), al_join_thread(3alleg5).</p>
