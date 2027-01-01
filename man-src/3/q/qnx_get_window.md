---
title: "qnx_get_window(3)"
name: "qnx_get_window"
section: "3"
letter: "q"
url: "/docs/linux/man/3-qnx_get_window/"
description: "qnx_get_window – Retrieves a handle to the window used by Allegro."
---

<p>qnx_get_window – Retrieves a handle to the window used by Allegro.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
PtWidget_t qnx_get_window(void);</code></pre><h2>DESCRIPTION</h2>
<p>Retrieves a handle to the window used by Allegro. Note that Allegro uses an underlying window even though you don't set any graphics mode, unless you have installed the neutral system driver (SYSTEM_NONE).</p>
