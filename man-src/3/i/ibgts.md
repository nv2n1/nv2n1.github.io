---
title: "ibgts(3)"
name: "ibgts"
section: "3"
letter: "i"
url: "/docs/linux/man/3-ibgts/"
description: "ibgts – release ATN (board)"
---

<p>ibgts – release ATN (board)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gpib/ib.h&gt;
int ibgts(int ud, int shadow_handshake);</code></pre><h2>DESCRIPTION</h2>
<p>ibgts() is the complement of ibcac(), and causes the board specified by the board descriptor <i>ud</i> to go to standby by releasing the ATN line. The board must be controller-in-change to change the state of the ATN line. If <i>shadow_handshake</i> is nonzero, then the board will handshake any data bytes it receives until it encounters an EOI or end-of-string character, or the ATN line is asserted again. The received data is discarded.</p>
<p>It is generally not necessary to call ibgts(). It is provided for advanced users who want direct, low-level access to the GPIB bus.</p> <h2>RETURN VALUE</h2>
<p>The value of ibsta is returned.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2003-2006, 2008 Frank Mori Hess</p>
