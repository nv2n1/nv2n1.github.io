---
title: "ares_library_initialized(3)"
name: "ares_library_initialized"
section: "3"
letter: "a"
url: "/docs/linux/man/3-ares_library_initialized/"
description: "ares_library_initialized – get the initialization state"
---

<p>ares_library_initialized – get the initialization state</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ares.h&gt;
int ares_library_initialized(void)</code></pre><h2>DESCRIPTION</h2>
<p>Returns information if c-ares needs to get initialized.</p> <h2>RETURN VALUE</h2>
<p><i>ARES_ENOTINITIALIZED</i> if not initialized and <i>ARES_SUCCESS</i> if no initialization is needed.</p> <h2>AVAILABILITY</h2>
<p>This function was first introduced in c-ares version 1.11.0</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-ares_library_init/">ares_library_init</a></b>(3), <b><a href="/docs/linux/man/3-ares_library_cleanup/">ares_library_cleanup</a></b>(3)</p>
