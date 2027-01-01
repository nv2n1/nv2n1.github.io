---
title: "ibpad(3)"
name: "ibpad"
section: "3"
letter: "i"
url: "/docs/linux/man/3-ibpad/"
description: "ibpad – set primary GPIB address (board or device)"
---

<p>ibpad – set primary GPIB address (board or device)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gpib/ib.h&gt;
int ibpad(int ud, int pad);</code></pre><h2>DESCRIPTION</h2>
<p>ibpad() sets the GPIB primary address to <i>pad</i> for the device or board specified by the descriptor <i>ud</i>. If <i>ud</i> is a device descriptor, then the setting is local to the descriptor (it does not affect the behaviour of calls using other descriptors, even if they refer to the same physical device). If <i>ud</i> is a board descriptor, then the board's primary address is changed immediately, which is a global change affecting anything (even other processes) using the board. Valid GPIB primary addresses are in the range from 0 to 30.</p> <h2>RETURN VALUE</h2>
<p>The value of ibsta is returned.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2003-2006, 2008 Frank Mori Hess</p>
