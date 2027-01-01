---
title: "al_wait_cond_until(3)"
name: "al_wait_cond_until"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_wait_cond_until/"
description: "al_wait_cond_until – Allegro 5 API"
---

<p>al_wait_cond_until – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
int al_wait_cond_until(ALLEGRO_COND *cond, ALLEGRO_MUTEX *mutex,
   const ALLEGRO_TIMEOUT *timeout)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Like al_wait_cond(3alleg5) but the call can return if the absolute time passes timeout before the condition is signalled.</p>
<p>Returns zero on success, non-zero if the call timed out.</p> <h2>SEE ALSO</h2>
<p>al_wait_cond(3alleg5)</p>
