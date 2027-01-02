---
title: "lxi_init(3)"
name: "lxi_init"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lxi_init/"
description: "lxi_init – initialize LXI library"
---

<p>lxi_init – initialize LXI library</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;lxi.h&gt;
int lxi_init(void);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>lxi_init()</b> function initializes the LXI library. This is required before calling any other available lxi functions.</p>
 <h2>RETURN VALUE</h2>
<p>Upon successful completion <b>lxi_init()</b> returns <b>LXI_OK</b> , or <b>LXI_ERROR</b> if an error occurred.</p>
 <h2>SEE ALSO</h2>
<p><b>lxi_connect</b>(3), <b>lxi_send</b>(3), <b>lxi_receive</b>(3), <b>lxi_disconnect</b>(3),</p>
