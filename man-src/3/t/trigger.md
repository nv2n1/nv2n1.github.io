---
title: "trigger(3)"
name: "trigger"
section: "3"
letter: "t"
url: "/docs/linux/man/3-trigger/"
description: "Trigger – trigger multiple devices"
---

<p>Trigger – trigger multiple devices</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gpib/ib.h&gt;
void TriggerList(int board_desc, Addr4882_t addressList[]);</code></pre><h2>DESCRIPTION</h2>
<p>TriggerList() sends a GET (group execute trigger) command byte to all the devices specified in the <i>addressList</i> array. If no addresses are specified in <i>addressList</i> then the GET command byte is sent without performing any addressing.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2003-2006, 2008 Frank Mori Hess</p>
