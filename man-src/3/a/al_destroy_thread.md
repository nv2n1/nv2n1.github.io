---
title: "al_destroy_thread(3)"
name: "al_destroy_thread"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_destroy_thread/"
description: "al_destroy_thread – Allegro 5 API"
---

<p>al_destroy_thread – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
void al_destroy_thread(ALLEGRO_THREAD *thread)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Free the resources used by a thread. Implicitly performs al_join_thread(3alleg5) on the thread if it hasn’t been done already.</p>
<p>Does nothing if thread is NULL.</p> <h2>SEE ALSO</h2>
<p>al_join_thread(3alleg5).</p>
