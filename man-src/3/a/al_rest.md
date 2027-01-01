---
title: "al_rest(3)"
name: "al_rest"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_rest/"
description: "al_rest – Allegro 5 API"
---

<p>al_rest – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
void al_rest(double seconds)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Waits for the specified number of seconds. This tells the system to pause the current thread for the given amount of time. With some operating systems, the accuracy can be in the order of 10ms. That is, even</p>
<dl> 
 
<dd> <pre>al_rest(0.000001)
    </pre> </dd>
</dl>
<p>might pause for something like 10ms. Also see the section on Timer routines for easier ways to time your program without using up all CPU.</p>
