---
title: "ibonl(3)"
name: "ibonl"
section: "3"
letter: "i"
url: "/docs/linux/man/3-ibonl/"
description: "ibonl – close or reinitialize descriptor (board or device)"
---

<p>ibonl – close or reinitialize descriptor (board or device)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gpib/ib.h&gt;
int ibonl(int ud, int online);</code></pre><h2>DESCRIPTION</h2>
<p>If the parameter <i>online</i> is zero, then ibonl() frees the resources associated with the board or device descriptor <i>ud</i>. The descriptor cannot be used again after the ibonl() call. The parameter <i>ud</i> cannot be a board index (aka minor).</p>
<p>If the parameter <i>online</i> is nonzero, then all the settings associated with the descriptor (GPIB address, end-of-string mode, timeout, etc.) are reset to their 'default' values. The 'default' values are the settings the descriptor had when it was first obtained with ibdev() or ibfind(). The parameter <i>ud</i> can be a board index (aka minor). The 'default' values are the standard default values as modified by the corresponding gpib.conf interface definition.</p> <h2>RETURN VALUE</h2>
<p>The value of ibsta is returned.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2003-2006, 2008 Frank Mori Hess</p>
