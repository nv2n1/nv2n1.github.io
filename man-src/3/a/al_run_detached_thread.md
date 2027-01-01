---
title: "al_run_detached_thread(3)"
name: "al_run_detached_thread"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_run_detached_thread/"
description: "al_run_detached_thread – Allegro 5 API"
---

<p>al_run_detached_thread – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
void al_run_detached_thread(void *(*proc)(void *arg), void *arg)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Runs the passed function in its own thread, with arg passed to it as only parameter. This is similar to calling al_create_thread(3alleg5), al_start_thread(3alleg5) and (after the thread has finished) al_destroy_thread(3alleg5) - but you don’t have the possibility of ever calling al_join_thread(3alleg5) on the thread.</p>
