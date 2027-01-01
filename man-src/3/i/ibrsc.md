---
title: "ibrsc(3)"
name: "ibrsc"
section: "3"
letter: "i"
url: "/docs/linux/man/3-ibrsc/"
description: "ibrsc – request system control (board)"
---

<p>ibrsc – request system control (board)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gpib/ib.h&gt;
int ibrsc(int ud, int request_control);</code></pre><h2>DESCRIPTION</h2>
<p>If <i>request_control</i> is nonzero, then the board specified by the board descriptor <i>ud</i> is made system controller. If <i>request_control</i> is zero, then the board releases system control.</p>
<p>The system controller has the ability to assert the REN and IFC lines, and is typically also the controller-in-charge. Automatic assertion of REN is controlled with ibconfig(). If the IbcSRE configuration option has been set for the board descriptor <i>ud</i> then REN will automatically be asserted when the board becomes system controller. The configuration option IbcSRE is set by default. A GPIB bus may not have more than one system controller.</p> <h2>RETURN VALUE</h2>
<p>The value of ibsta is returned.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2003-2006, 2008 Frank Mori Hess</p>
