---
title: "lxi_send(3)"
name: "lxi_send"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lxi_send/"
description: "lxi_send – send message to LXI device"
---

<p>lxi_send – send message to LXI device</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;lxi.h&gt;
int lxi_send(int device, char *message, int length, int timeout);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>lxi_send()</b> function sends <i>length</i> bytes from the message buffer pointed to by <i>message</i></p>

<p>The <i>timeout</i> is in milliseconds.</p>
 <h2>RETURN VALUE</h2>
<p>Upon successful completion <b>lxi_send()</b> returns the number of bytes successfully sent, or <b>LXI_ERROR</b> if an error occurred.</p>
 <h2>SEE ALSO</h2>
<p><b>lxi_open</b>(3), <b>lxi_receive</b>(3), <b>lxi_disconnect</b>(3),</p>
