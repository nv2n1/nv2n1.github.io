---
title: "ibwrt(3)"
name: "ibwrt"
section: "3"
letter: "i"
url: "/docs/linux/man/3-ibwrt/"
description: "ibwrt – write data bytes (board or device)"
---

<p>ibwrt – write data bytes (board or device)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gpib/ib.h&gt;
int ibwrt(int ud, const void *data, long num_bytes);</code></pre><h2>DESCRIPTION</h2>
<p>ibwrt() is used to write data bytes to a device or board. The argument <i>ud</i> can be either a device or board descriptor. <i>num_bytes</i> specifies how many bytes are written from the user-supplied array <i>data</i>. EOI may be asserted with the last byte sent or when the end-of-string character is sent (see ibeos() and ibeot()). The write operation may be interrupted by a timeout (see ibtmo()), the board receiving a device clear command, or receiving an interface clear.</p>
<p>If <i>ud</i> is a device descriptor, then the library automatically handles addressing the device as listener and the interface board as talker, before sending the data bytes onto the bus.</p>
<p>If <i>ud</i> is a board descriptor, the board simply writes the data onto the bus. The controller-in-charge must address the board as talker.</p>
<p>After the ibwrt() call, ibcnt and ibcntl are set to the number of bytes written.</p> <h2>RETURN VALUE</h2>
<p>The value of ibsta is returned.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2003-2006, 2008 Frank Mori Hess</p>
