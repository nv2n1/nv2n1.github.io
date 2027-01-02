---
title: "lxi_connect(3)"
name: "lxi_connect"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lxi_connect/"
description: "lxi_connect – connect to LXI device"
---

<p>lxi_connect – connect to LXI device</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;lxi.h&gt;
int lxi_connect(char *address, int port, char *name, int timeout, lxi_protocol_t protocol);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>lxi_connect()</b> function connects to a LXI device with <i>name</i> at IP address pointed to by <i>address</i></p>

<p>If <i>name</i> is NULL then the default name &quot;inst0&quot; will be used.</p>

<p><i>protocol</i> is either VXI11 or RAW.</p>

<p>If <i>protocol</i> is RAW then <i>port</i> will be used as destination port.</p>

<p>The <i>timeout</i> is in milliseconds.</p>
 <h2>RETURN VALUE</h2>
<p>Upon successful completion <b>lxi_connect()</b> returns a new connection handle, or <b>LXI_ERROR</b> if an error occurred.</p>
 <h2>SEE ALSO</h2>
<p><b>lxi_send</b>(3), <b>lxi_receive</b>(3), <b>lxi_disconnect</b>(3),</p>
