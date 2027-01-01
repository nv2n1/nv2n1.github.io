---
title: "EnableLocal(3)"
name: "enablelocal"
section: "3"
letter: "e"
url: "/docs/linux/man/3-enablelocal/"
description: "EnableLocal – put devices into local mode."
---

<p>EnableLocal – put devices into local mode.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gpib/ib.h&gt;
void EnableLocal(int board_desc, const Addr4882_t addressList[]);</code></pre><h2>DESCRIPTION</h2>
<p>EnableLocal() addresses all of the devices in the <i>addressList</i> array as listeners then sends the GTL (go to local) command byte, causing them to enter local mode. This requires that the board is the controller-in-charge. Note that while the REN (remote enable) bus line is asserted, the devices will return to remote mode the next time they are addressed.</p>
<p>If <i>addressList</i> is empty or NULL, then the REN line is unasserted and all devices enter local mode. The board must be system controller to change the state of the REN line.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2003-2006, 2008 Frank Mori Hess</p>
