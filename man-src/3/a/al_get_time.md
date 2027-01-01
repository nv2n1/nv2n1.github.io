---
title: "al_get_time(3)"
name: "al_get_time"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_get_time/"
description: "al_get_time – Allegro 5 API"
---

<p>al_get_time – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
double al_get_time(void)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Return the number of seconds since the Allegro library was initialised. The return value is undefined if Allegro is uninitialised. The resolution depends on the used driver, but typically can be in the order of microseconds.</p>
