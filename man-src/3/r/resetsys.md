---
title: "ResetSys(3)"
name: "resetsys"
section: "3"
letter: "r"
url: "/docs/linux/man/3-resetsys/"
description: "ResetSys – reset system"
---

<p>ResetSys – reset system</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gpib/ib.h&gt;
void ResetSys(int board_desc, const Addr4882_t addressList[]);</code></pre><h2>DESCRIPTION</h2>
<p>ResetSys() has the following effects:</p>

<p>•The remote enable bus line is asserted.</p>

<p>•An interface clear is performed (the interface clear bus line is asserted for at least 100 microseconds).</p>

<p>•The device clear command is sent to all the devices on the bus.</p>

<p>•The *RST message is sent to every device specified in the <i>addressList</i>.</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2003-2006, 2008 Frank Mori Hess</p>
