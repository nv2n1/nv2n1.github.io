---
title: "TestSRQ(3)"
name: "testsrq"
section: "3"
letter: "t"
url: "/docs/linux/man/3-testsrq/"
description: "TestSRQ – query state of SRQ bus line"
---

<p>TestSRQ – query state of SRQ bus line</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gpib/ib.h&gt;
void TestSRQ(int board_desc, short *result);</code></pre><h2>DESCRIPTION</h2>
<p>TestSRQ() checks the state of the SRQ bus line and writes its state to the location specified by <i>result</i>. A '1' indicates the SRQ line is asserted, and a '0' indicates the line is not asserted.</p>
<p>Some boards lack the capability to report the status of the SRQ line. In such a case, an ECAP error is returned in iberr.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2003-2006, 2008 Frank Mori Hess</p>
