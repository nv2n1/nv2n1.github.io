---
title: "SendSetup(3)"
name: "sendsetup"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sendsetup/"
description: "SendSetup – perform send addressing"
---

<p>SendSetup – perform send addressing</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gpib/ib.h&gt;
void SendSetup(int board_desc, const Addr4882_t addressList[]);</code></pre><h2>DESCRIPTION</h2>
<p>SendSetup() addresses the devices in <i>addressList</i> as listeners, and addresses the interface board as talker. A subsequent SendDataBytes() call will write data to the devices.</p>
<p>You may find it simpler to use the slightly higher level functions Send() or SendList(), since they does not require addressing and writing of data to be performed separately.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2003-2006, 2008 Frank Mori Hess</p>
