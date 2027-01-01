---
title: "ibsre(3)"
name: "ibsre"
section: "3"
letter: "i"
url: "/docs/linux/man/3-ibsre/"
description: "ibsre – set remote enable (board)"
---

<p>ibsre – set remote enable (board)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gpib/ib.h&gt;
int ibsre(int ud, int enable);</code></pre><h2>DESCRIPTION</h2>
<p>If <i>enable</i> is nonzero, then the board specified by the board descriptor <i>ud</i> asserts the REN line. If <i>enable</i> is zero, the REN line is unasserted. The board must be the system controller.</p> <h2>RETURN VALUE</h2>
<p>The value of ibsta is returned.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2003-2006, 2008 Frank Mori Hess</p>
