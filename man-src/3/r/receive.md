---
title: "Receive(3)"
name: "receive"
section: "3"
letter: "r"
url: "/docs/linux/man/3-receive/"
description: "Receive – perform receive addressing and read data"
---

<p>Receive – perform receive addressing and read data</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gpib/ib.h&gt;
void Receive(int board_desc, Addr4882_t address, void *buffer, long count, int termination);</code></pre><h2>DESCRIPTION</h2>
<p>Receive() performs the necessary addressing, then reads data from the device specified by <i>address</i>. It is equivalent to a ReceiveSetup() call followed by a RcvRespMsg() call.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2003-2006, 2008 Frank Mori Hess</p>
