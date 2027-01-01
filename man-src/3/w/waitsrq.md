---
title: "WaitSRQ(3)"
name: "waitsrq"
section: "3"
letter: "w"
url: "/docs/linux/man/3-waitsrq/"
description: "WaitSRQ – sleep until the SRQ bus line is asserted"
---

<p>WaitSRQ – sleep until the SRQ bus line is asserted</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gpib/ib.h&gt;
void WaitSRQ(int board_desc, short *result);</code></pre><h2>DESCRIPTION</h2>
<p>WaitSRQ() sleeps until either the SRQ bus line is asserted, or a timeout (see ibtmo()) occurs. A '1' will be written to the location specified by <i>result</i> if SRQ was asserted, and a '0' will be written if the function timed out.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2003-2006, 2008 Frank Mori Hess</p>
