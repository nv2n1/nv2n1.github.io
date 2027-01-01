---
title: "ibtrg(3)"
name: "ibtrg"
section: "3"
letter: "i"
url: "/docs/linux/man/3-ibtrg/"
description: "ibtrg – trigger device (device)"
---

<p>ibtrg – trigger device (device)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gpib/ib.h&gt;
int ibtrg(int ud);</code></pre><h2>DESCRIPTION</h2>
<p>ibtrg() sends a GET (group execute trigger) command byte to the device specified by the device descriptor <i>ud</i>.</p> <h2>RETURN VALUE</h2>
<p>The value of ibsta is returned.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2003-2006, 2008 Frank Mori Hess</p>
