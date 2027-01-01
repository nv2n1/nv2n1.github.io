---
title: "DevClearList(3)"
name: "devclearlist"
section: "3"
letter: "d"
url: "/docs/linux/man/3-devclearlist/"
description: "DevClearList – clear multiple devices"
---

<p>DevClearList – clear multiple devices</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gpib/ib.h&gt;
void DevClearList(int board_desc, const Addr4882_t addressList[]);</code></pre><h2>DESCRIPTION</h2>
<p>DevClear() causes the interface board specified by <i>board_desc</i> to send the clear command simultaneously to all the GPIB addresses specified by the <i>addressList</i> array. If <i>addressList</i> is empty or NULL, then the clear command is sent to all devices on the bus. If you only wish to clear a single device, DevClear() or ibclr() may be slightly more convenient.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2003-2006, 2008 Frank Mori Hess</p>
