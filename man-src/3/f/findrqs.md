---
title: "FindRQS(3)"
name: "findrqs"
section: "3"
letter: "f"
url: "/docs/linux/man/3-findrqs/"
description: "FindRQS – find device requesting service and read its status byte"
---

<p>FindRQS – find device requesting service and read its status byte</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gpib/ib.h&gt;
void FindRQS(int board_desc, const Addr4882_t addressList[], short *status);</code></pre><h2>DESCRIPTION</h2>
<p>FindRQS will serial poll the GPIB addresses specified in the <i>addressList</i> array until it finds a device requesting service. The status byte of the device requesting service is stored in the location specified by <i>status</i>. The <i>addressList</i> array index of the device requesting service is returned in ibcnt. If no device requesting service is found, an ETAB error is returned in iberr.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2003-2006, 2008 Frank Mori Hess</p>
