---
title: "al_join_thread(3)"
name: "al_join_thread"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_join_thread/"
description: "al_join_thread – Allegro 5 API"
---

<p>al_join_thread – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
void al_join_thread(ALLEGRO_THREAD *thread, void **ret_value)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Wait for the thread to finish executing. This implicitly calls al_set_thread_should_stop(3alleg5) first.</p>
<p>If ret_value is non-NULL, the value returned by the thread function will be stored at the location pointed to by ret_value.</p> <h2>SEE ALSO</h2>
<p>al_set_thread_should_stop(3alleg5), al_get_thread_should_stop(3alleg5), al_destroy_thread(3alleg5).</p>
