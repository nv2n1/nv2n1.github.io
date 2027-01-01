---
title: "al_destroy_cond(3)"
name: "al_destroy_cond"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_destroy_cond/"
description: "al_destroy_cond – Allegro 5 API"
---

<p>al_destroy_cond – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
void al_destroy_cond(ALLEGRO_COND *cond)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Destroy a condition variable.</p>
<p>Destroying a condition variable which has threads block on it results in undefined behaviour.</p>
<p>Does nothing if cond is NULL.</p>
