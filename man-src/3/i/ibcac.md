---
title: "ibcac(3)"
name: "ibcac"
section: "3"
letter: "i"
url: "/docs/linux/man/3-ibcac/"
description: "ibcac – assert ATN (board)"
---

<p>ibcac – assert ATN (board)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gpib/ib.h&gt;
int ibcac(int ud, int synchronous);</code></pre><h2>DESCRIPTION</h2>
<p>ibcac() causes the board specified by the board descriptor <i>ud</i> to become active controller by asserting the ATN line. The board must be controller-in-change in order to assert ATN. If <i>synchronous</i> is nonzero, then the board will wait for a data byte on the bus to complete its transfer before asserting ATN. If the synchronous attempt times out, or <i>synchronous</i> is zero, then ATN will be asserted immediately.</p>
<p>It is generally not necessary to call ibcac(). It is provided for advanced users who want direct, low-level access to the GPIB bus.</p> <h2>RETURN VALUE</h2>
<p>The value of ibsta is returned.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2003-2006, 2008 Frank Mori Hess</p>
