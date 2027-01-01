---
title: "lock_bitmap(3)"
name: "lock_bitmap"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lock_bitmap/"
description: "lock_bitmap – Locks the memory used by a bitmap. Allegro game programming library."
---

<p>lock_bitmap – Locks the memory used by a bitmap. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
void lock_bitmap(BITMAP *bitmap);</code></pre><h2>DESCRIPTION</h2>
<p>Under DOS, locks all the memory used by a bitmap. You don't normally need to call this function unless you are doing very weird things in your program.</p>
