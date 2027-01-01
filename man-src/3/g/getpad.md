---
title: "GetPAD(3)"
name: "getpad"
section: "3"
letter: "g"
url: "/docs/linux/man/3-getpad/"
description: "GetPAD – extract primary address from an Addr4882_t value"
---

<p>GetPAD – extract primary address from an Addr4882_t value</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gpib/ib.h&gt;
static __inline__ unsigned int GetPAD(Addr4882_t address);</code></pre><h2>DESCRIPTION</h2>
<p>GetPAD() extracts the primary address packed into the Addr4882_t value <i>address</i>.</p> <h2>RETURN VALUE</h2>
<p>The primary GPIB address (from 0 through 30) stored in <i>address</i>.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2003-2006, 2008 Frank Mori Hess</p>
