---
title: "lock_variable(3)"
name: "lock_variable"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lock_variable/"
description: "LOCK_VARIABLE – Locks the memory of a variable used by a timer. Allegro game programming library."
---

<p>LOCK_VARIABLE – Locks the memory of a variable used by a timer. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
Macro LOCK_VARIABLE(variable_name);</code></pre><h2>DESCRIPTION</h2>
<p>Due to interrupts, you are required to lock all the memory used by your timer routines. See the description of install_int_ex() for a more detailed explanation and usage example.</p>
 <h2>SEE ALSO</h2>
<p><b>install_int</b>(3alleg4), <b>install_int_ex</b>(3alleg4), <b>exscn3d</b>(3alleg4), <b>exsprite</b>(3alleg4), <b>exswitch</b>(3alleg4), <b>extimer</b>(3alleg4), <b>exupdate</b>(3alleg4), <b>exzbuf</b>(3alleg4)</p>
