---
title: "al_get_thread_should_stop(3)"
name: "al_get_thread_should_stop"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_get_thread_should_stop/"
description: "al_get_thread_should_stop – Allegro 5 API"
---

<p>al_get_thread_should_stop – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
bool al_get_thread_should_stop(ALLEGRO_THREAD *thread)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Check if another thread is waiting for thread to stop. Threads which run in a loop should check this periodically and act on it when convenient.</p>
<p>Returns true if another thread has called al_join_thread(3alleg5) or al_set_thread_should_stop(3alleg5) on this thread.</p> <h2>SEE ALSO</h2>
<p>al_join_thread(3alleg5), al_set_thread_should_stop(3alleg5).</p> <p><i>Note:</i> We don’t support forceful killing of threads.</p>
