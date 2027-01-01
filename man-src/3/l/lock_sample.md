---
title: "lock_sample(3)"
name: "lock_sample"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lock_sample/"
description: "lock_sample – Locks all the memory used by a sample. Allegro game programming library."
---

<p>lock_sample – Locks all the memory used by a sample. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
void lock_sample(SAMPLE *spl);</code></pre><h2>DESCRIPTION</h2>
<p>Under DOS, locks all the memory used by a sample. You don't normally need to call this function because load_sample() and create_sample() do it for you.</p>
 <h2>SEE ALSO</h2>
<p><b>load_sample</b>(3alleg4), <b>create_sample</b>(3alleg4)</p>
