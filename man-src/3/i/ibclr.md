---
title: "ibclr(3)"
name: "ibclr"
section: "3"
letter: "i"
url: "/docs/linux/man/3-ibclr/"
description: "ibclr – clear device (device)"
---

<p>ibclr – clear device (device)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gpib/ib.h&gt;
int ibclr(int ud);</code></pre><h2>DESCRIPTION</h2>
<p>ibclr() sends the clear command to the device specified by <i>ud</i>.</p> <h2>RETURN VALUE</h2>
<p>The value of ibsta is returned.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2003-2006, 2008 Frank Mori Hess</p>
