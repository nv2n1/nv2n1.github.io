---
title: "al_broadcast_cond(3)"
name: "al_broadcast_cond"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_broadcast_cond/"
description: "al_broadcast_cond – Allegro 5 API"
---

<p>al_broadcast_cond – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
void al_broadcast_cond(ALLEGRO_COND *cond)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Unblock all threads currently waiting on a condition variable. That is, broadcast that some condition which those threads were waiting for has become true.</p> <h2>SEE ALSO</h2>
<p>al_signal_cond(3alleg5).</p> <p><i>Note:</i> The pthreads spec says to lock the mutex associated with cond before signalling for predictable scheduling behaviour.</p>
