---
title: "GetSAD(3)"
name: "getsad"
section: "3"
letter: "g"
url: "/docs/linux/man/3-getsad/"
description: "GetSAD – extract secondary address from an Addr4882_t value"
---

<p>GetSAD – extract secondary address from an Addr4882_t value</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gpib/ib.h&gt;
static __inline__ unsigned int GetSAD(Addr4882_t address);</code></pre><h2>DESCRIPTION</h2>
<p>GetSAD() extracts the secondary address packed into the Addr4882_t value <i>address</i>.</p> <h2>RETURN VALUE</h2>
<p>The secondary GPIB address (from 0x60 through 0x7f, or 0 for none) stored in <i>address</i>.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2003-2006, 2008 Frank Mori Hess</p>
