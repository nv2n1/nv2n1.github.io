---
title: "end_of_function(3)"
name: "end_of_function"
section: "3"
letter: "e"
url: "/docs/linux/man/3-end_of_function/"
description: "END_OF_FUNCTION – Locks the code used by a timer. Allegro game programming library."
---

<p>END_OF_FUNCTION – Locks the code used by a timer. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
Macro END_OF_FUNCTION(function_name);</code></pre><h2>DESCRIPTION</h2>
<p>Due to interrupts, you are required to lock all the code used by your timer routines. See the description of install_int_ex() for a more detailed explanation and usage example.</p>
 <h2>SEE ALSO</h2>
<p><b>install_int</b>(3alleg4), <b>install_int_ex</b>(3alleg4), <b>exkeys</b>(3alleg4), <b>exscn3d</b>(3alleg4), <b>exsprite</b>(3alleg4), <b>exswitch</b>(3alleg4), <b>extimer</b>(3alleg4), <b>exupdate</b>(3alleg4), <b>exzbuf</b>(3alleg4)</p>
