---
title: "al_start_thread(3)"
name: "al_start_thread"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_start_thread/"
description: "al_start_thread – Allegro 5 API"
---

<p>al_start_thread – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
void al_start_thread(ALLEGRO_THREAD *thread)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>When a thread is created, it is initially in a suspended state. Calling al_start_thread(3alleg5) will start its actual execution.</p>
<p>Starting a thread which has already been started does nothing.</p> <h2>SEE ALSO</h2>
<p>al_create_thread(3alleg5).</p>
