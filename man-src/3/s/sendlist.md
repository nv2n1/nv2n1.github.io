---
title: "SendList(3)"
name: "sendlist"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sendlist/"
description: "SendList – write data to multiple devices"
---

<p>SendList – write data to multiple devices</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gpib/ib.h&gt;
void SendList(int board_desc, const Addr4882_t addressList[], const void *data, long count, int eot_mode);</code></pre><h2>DESCRIPTION</h2>
<p>SendList() addresses the devices in <i>addressList</i> as listeners, then writes the contents of the array <i>data</i> to them. It is equivalent to a SendSetup() call followed by a SendDataBytes() call.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2003-2006, 2008 Frank Mori Hess</p>
