---
title: "ReadStatusByte(3)"
name: "readstatusbyte"
section: "3"
letter: "r"
url: "/docs/linux/man/3-readstatusbyte/"
description: "ReadStatusByte – serial poll a device"
---

<p>ReadStatusByte – serial poll a device</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gpib/ib.h&gt;
void ReadStatusByte(int board_desc, Addr4882_t address, short *result);</code></pre><h2>DESCRIPTION</h2>
<p>ReadStatusByte() causes the board specified by the board descriptor <i>board_desc</i> to serial poll the GPIB address specified by <i>address</i>. The status byte is stored at the location specified by the <i>result</i> pointer. If you wish to serial poll multiple devices, it may be slightly more efficient to use AllSPoll(). Serial polls may also be conducted with the 'traditional API' function ibrsp().</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2003-2006, 2008 Frank Mori Hess</p>
