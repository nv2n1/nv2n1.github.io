---
title: "ibist(3)"
name: "ibist"
section: "3"
letter: "i"
url: "/docs/linux/man/3-ibist/"
description: "ibist – set individual status bit (board)"
---

<p>ibist – set individual status bit (board)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gpib/ib.h&gt;
int ibist(int ud, int ist);</code></pre><h2>DESCRIPTION</h2>
<p>If <i>ist</i> is nonzero, then the individual status bit of the board specified by the board descriptor <i>ud</i> is set. If <i>ist</i> is zero then the individual status bit is cleared. The individual status bit is sent by the board in response to parallel polls.</p>
<p>On success, iberr is set to the previous ist value.</p> <h2>RETURN VALUE</h2>
<p>The value of ibsta is returned.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2003-2006, 2008 Frank Mori Hess</p>
