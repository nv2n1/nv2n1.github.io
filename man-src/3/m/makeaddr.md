---
title: "MakeAddr(3)"
name: "makeaddr"
section: "3"
letter: "m"
url: "/docs/linux/man/3-makeaddr/"
description: "MakeAddr – pack primary and secondary address into an Addr4882_t value"
---

<p>MakeAddr – pack primary and secondary address into an Addr4882_t value</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gpib/ib.h&gt;
static __inline__ Addr4882_t MakeAddr(unsigned int pad, unsigned int sad);</code></pre><h2>DESCRIPTION</h2>
<p>MakeAddr() generates an Addr4882_t value that corresponds to the specified primary address <i>pad</i> and secondary address <i>sad</i>. It does so by putting <i>pad</i> into the least significant byte and left shifting <i>sad</i> up to the next byte.</p> <h2>EXAMPLES</h2> <pre>Addr4882_t addressList[ 5 ];
addressList[ 0 ] = 5 /* primary address 5, no secondary address */
addressList[ 1 ] = MakeAddr(3, 0); /* primary address 3, no secondary address */
addressList[ 2 ] = MakeAddr(7, 0x70); /* primary address 3, secondary address 16 */
addressList[ 3 ] = MakeAddr(20, MSA(9)); /* primary address 20, secondary address 9 */
addressList[ 4 ] = NOADDR;</pre> <h2>RETURN VALUE</h2>
<p>An Addr4882_t value corresponding to the specified primary and secondary GPIB address.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2003-2006, 2008 Frank Mori Hess</p>
