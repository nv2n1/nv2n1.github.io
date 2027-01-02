---
title: "lxi_disconnect(3)"
name: "lxi_disconnect"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lxi_disconnect/"
description: "lxi_disconnect – disconnect a LXI connection"
---

<p>lxi_disconnect – disconnect a LXI connection</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;lxi.h&gt;
int lxi_disconnect(int device);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>lxi_disconnect()</b> function disconnects an existing LXI connection handle pointed to by <i>device</i></p>
 <h2>RETURN VALUE</h2>
<p>Upon successful completion <b>lxi_disconnect()</b> returns <b>LXI_OK</b> , else <b>LXI_ERROR</b> is returned if an error occurred.</p>
 <h2>SEE ALSO</h2>
<p><b>lxi_send</b>(3), <b>lxi_receive</b>(3), <b>lxi_disconnect</b>(3),</p>
