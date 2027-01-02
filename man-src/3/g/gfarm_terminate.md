---
title: "gfarm_terminate(3)"
name: "gfarm_terminate"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gfarm_terminate/"
description: "gfarm_terminate – terminate the Gfarm execution environment for client"
---

<p>gfarm_terminate – terminate the Gfarm execution environment for client</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gfarm/gfarm.h&gt;
gfarm_error_t gfarm_terminate(void);</code></pre><h2>DESCRIPTION</h2>
<p><b>gfarm_terminate()</b> terminates the Gfarm execution environment for client application.</p> <h2>RETURN VALUES</h2>
<p><b>GFARM_ERR_NO_ERROR</b></p>
<p>The function terminated successfully.</p>
<p>Others</p>
<p>An error except the above occurred. The reason is shown by <b>gfarm_error_string</b>(3).</p> <h2>SEE ALSO</h2>
<p><b>gfarm_initialize</b>(3)</p>
