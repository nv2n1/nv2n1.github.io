---
title: "ibrd(3)"
name: "ibrd"
section: "3"
letter: "i"
url: "/docs/linux/man/3-ibrd/"
description: "ibrd – read data bytes (board or device)"
---

<p>ibrd – read data bytes (board or device)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gpib/ib.h&gt;
int ibrd(int ud, void *buffer, long num_bytes);</code></pre><h2>DESCRIPTION</h2>
<p>ibrd() is used to read data bytes from a device or board. The argument <i>ud</i> can be either a device or board descriptor. Up to <i>num_bytes</i> bytes are read into the user-supplied array <i>buffer</i>. The read may be terminated by a timeout occuring(see ibtmo()), the talker asserting the EOI line, the board receiving the end-of-string character (see ibeos()), receiving a device clear command, or receiving an interface clear.</p>
<p>If <i>ud</i> is a device descriptor, then the library automatically handles addressing the device as talker and the interface board as listener before performing the read.</p>
<p>If <i>ud</i> is a board descriptor, no addressing is performed and the board must be addressed as a listener by the controller-in-charge.</p>
<p>After the ibrd() call, ibcnt and ibcntl are set to the number of bytes read.</p> <h2>RETURN VALUE</h2>
<p>The value of ibsta is returned.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2003-2006, 2008 Frank Mori Hess</p>
