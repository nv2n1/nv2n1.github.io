---
title: "ReceiveSetup(3)"
name: "receivesetup"
section: "3"
letter: "r"
url: "/docs/linux/man/3-receivesetup/"
description: "ReceiveSetup – perform receive addressing"
---

<p>ReceiveSetup – perform receive addressing</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gpib/ib.h&gt;
void ReceiveSetup(int board_desc, Addr4882_t address);</code></pre><h2>DESCRIPTION</h2>
<p>ReceiveSetup() addresses the device specified by <i>address</i> as talker, and addresses the interface board as listener. A subsequent RcvRespMsg() call will read data from the device.</p>
<p>You may find it simpler to use the slightly higher level function Receive(), since it does not require addressing and reading of data to be performed separately.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2003-2006, 2008 Frank Mori Hess</p>
