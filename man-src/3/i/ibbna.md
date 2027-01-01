---
title: "ibbna(3)"
name: "ibbna"
section: "3"
letter: "i"
url: "/docs/linux/man/3-ibbna/"
description: "ibbna – change access board (device)"
---

<p>ibbna – change access board (device)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gpib/ib.h&gt;
int ibbna(int ud, const char *name);</code></pre><h2>DESCRIPTION</h2>
<p>ibbna() changes the GPIB interface board used to access the device specified by <i>ud</i>. Subsequent device level calls using the descriptor <i>ud</i> will assume the device is connected to the interface board specified by <i>name</i>. If you wish to specify a device's new access board by board index instead of name, you can use the IbcBNA option of ibconfig().</p>
<p>The name of a board can be specified in the configuration file gpib.conf.</p>
<p>On success, iberr is set to the board index of the device's old access board.</p> <h2>RETURN VALUE</h2>
<p>The value of ibsta is returned.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2003-2006, 2008 Frank Mori Hess</p>
