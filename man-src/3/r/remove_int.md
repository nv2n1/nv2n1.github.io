---
title: "remove_int(3)"
name: "remove_int"
section: "3"
letter: "r"
url: "/docs/linux/man/3-remove_int/"
description: "remove_int – Removes a timers. Allegro game programming library."
---

<p>remove_int – Removes a timers. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
void remove_int(void (*proc)());</code></pre><h2>DESCRIPTION</h2>
<p>Removes a function from the list of user interrupt routines. At program termination, allegro_exit() does this automatically.</p>
 <h2>SEE ALSO</h2>
<p><b>install_int</b>(3alleg4), <b>install_int_ex</b>(3alleg4), <b>remove_param_int</b>(3alleg4)</p>
