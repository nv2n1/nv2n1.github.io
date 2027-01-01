---
title: "ibrsv(3)"
name: "ibrsv"
section: "3"
letter: "i"
url: "/docs/linux/man/3-ibrsv/"
description: "ibrsv – request service (board)"
---

<p>ibrsv – request service (board)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gpib/ib.h&gt;
int ibrsv(int ud, int status_byte);</code></pre><h2>DESCRIPTION</h2>
<p>The serial poll response byte of the board specified by the board descriptor <i>ud</i> is set to <i>status_byte</i>. If MSS (bit 6 in <i>status_byte</i>) is set, then the IEEE 488.2 local message &quot;reqt&quot; will be set true, causing the board to request service by asserting the SRQ line. If the MSS bit is clear, then the &quot;reqf&quot; message will be set true, causing the board to stop requesting service.</p>
<p>Boards will also automatically stop requesting service when they are serial polled by the controller.</p>
<p>This function follows the implementation technique described in IEEE 488.2 section 11.3.3.4.3. It is prone to generating spurious requests for service, which are permitted by 488.2 but less than ideal. In order to avoid spurious requests, use ibrsv2() instead.</p> <h2>RETURN VALUE</h2>
<p>The value of ibsta is returned.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2003-2006, 2008 Frank Mori Hess</p>
