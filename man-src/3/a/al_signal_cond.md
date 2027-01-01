---
title: "al_signal_cond(3)"
name: "al_signal_cond"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_signal_cond/"
description: "al_signal_cond – Allegro 5 API"
---

<p>al_signal_cond – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
void al_signal_cond(ALLEGRO_COND *cond)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Unblock at least one thread waiting on a condition variable.</p>
<p>Generally you should use al_broadcast_cond(3alleg5) but al_signal_cond(3alleg5) may be more efficient when it’s applicable.</p> <h2>SEE ALSO</h2>
<p>al_broadcast_cond(3alleg5).</p>
