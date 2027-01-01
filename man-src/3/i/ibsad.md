---
title: "ibsad(3)"
name: "ibsad"
section: "3"
letter: "i"
url: "/docs/linux/man/3-ibsad/"
description: "ibsad – set secondary GPIB address (board or device)"
---

<p>ibsad – set secondary GPIB address (board or device)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gpib/ib.h&gt;
int ibsad(int ud, int sad);</code></pre><h2>DESCRIPTION</h2>
<p>ibsad() sets the GPIB secondary address of the device or board specified by the descriptor <i>ud</i>. If <i>ud</i> is a device descriptor, then the setting is local to the descriptor (it does not affect the behaviour of calls using other descriptors, even if they refer to the same physical device). If <i>ud</i> is a board descriptor, then the board's secondary address is changed immediately, which is a global change affecting anything (even other processes) using the board.</p>
<p>This library follows NI's unfortunate convention of adding 0x60 hexadecimal (96 decimal) to secondary addresses. That is, if you wish to set the secondary address to 3, you should set <i>sad</i> to 0x63. Setting <i>sad</i> to 0 disables the use of secondary addressing. Valid GPIB secondary addresses are in the range from 0 to 31 (which correspond to <i>sad</i> values of 0x60 to 0x7f).</p> <h2>RETURN VALUE</h2>
<p>The value of ibsta is returned.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2003-2006, 2008 Frank Mori Hess</p>
