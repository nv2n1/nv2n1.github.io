---
title: "allegro_init(3)"
name: "allegro_init"
section: "3"
letter: "a"
url: "/docs/linux/man/3-allegro_init/"
description: "allegro_init – Macro to initialise the Allegro library."
---

<p>allegro_init – Macro to initialise the Allegro library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
int allegro_init();</code></pre><h2>DESCRIPTION</h2>
<p>Macro which initialises the Allegro library. This is the same thing as calling install_allegro(SYSTEM_AUTODETECT, &amp;errno, atexit).</p>
 <h2>SEE ALSO</h2>
<p><b>install_allegro</b>(3alleg4), <b>allegro_exit</b>(3alleg4)</p>
