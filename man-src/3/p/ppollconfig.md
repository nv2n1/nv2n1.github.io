---
title: "PPollConfig(3)"
name: "ppollconfig"
section: "3"
letter: "p"
url: "/docs/linux/man/3-ppollconfig/"
description: "PPollConfig – configure a device's parallel poll response"
---

<p>PPollConfig – configure a device's parallel poll response</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gpib/ib.h&gt;
void PPollConfig(int board_desc, Addr4882_t address, int dio_line, int line_sense);</code></pre><h2>DESCRIPTION</h2>
<p>PPollConfig() configures the device specified by <i>address</i> to respond to parallel polls. The <i>dio_line</i> (valid values are 1 through 8) specifies which dio line the device being configured should use to send back its parallel poll response. The <i>line_sense</i> argument specifies the polarity of the response. If <i>line_sense</i> is nonzero, then the specified dio line will be asserted to indicate that the 'individual status bit' (or 'ist') is 1. If <i>sense</i> is zero, then the specified dio line will be asserted when ist is zero.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2003-2006, 2008 Frank Mori Hess</p>
