---
title: "PPollUnconfig(3)"
name: "ppollunconfig"
section: "3"
letter: "p"
url: "/docs/linux/man/3-ppollunconfig/"
description: "PPollUnconfig – disable devices' parallel poll response"
---

<p>PPollUnconfig – disable devices' parallel poll response</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gpib/ib.h&gt;
void PPollUnconfig(int board_desc, const Addr4882_t addressList[]);</code></pre><h2>DESCRIPTION</h2>
<p>PPollUnconfig() configures the devices specified by <i>addressList</i> to ignore parallel polls.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2003-2006, 2008 Frank Mori Hess</p>
