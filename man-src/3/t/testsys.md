---
title: "TestSys(3)"
name: "testsys"
section: "3"
letter: "t"
url: "/docs/linux/man/3-testsys/"
description: "TestSys – perform self-test queries on devices"
---

<p>TestSys – perform self-test queries on devices</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gpib/ib.h&gt;
void TestSys(int board_desc, const Addr4882_t addressList[], short results[]);</code></pre><h2>DESCRIPTION</h2>
<p>TestSys() sends the '*TST?' message to all the devices in the <i>addressList</i> array, then reads their responses into the <i>results</i> array. This will cause devices that conform to the IEEE 488.2 standard to perform a self-test and respond with a zero on success. A non-zero response indicates an error during the self-test.</p>
<p>The number of devices which responded with nonzero values from their self-tests is returned in ibcnt, ibcntl. If a device fails to respond to the *TST? query, an error will be flagged in ibsta (this is different than NI's documented behaviour which is broken).</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2003-2006, 2008 Frank Mori Hess</p>
