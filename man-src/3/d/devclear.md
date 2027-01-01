---
title: "DevClear(3)"
name: "devclear"
section: "3"
letter: "d"
url: "/docs/linux/man/3-devclear/"
description: "DevClear – clear a device"
---

<p>DevClear – clear a device</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gpib/ib.h&gt;
void DevClear(int board_desc, Addr4882_t address);</code></pre><h2>DESCRIPTION</h2>
<p>DevClear() causes the interface board specified by <i>board_desc</i> to send the clear command to the GPIB address specified by <i>address</i>. If you wish to clear multiple devices simultaneously, use DevClearList()</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2003-2006, 2008 Frank Mori Hess</p>
