---
title: "PPE_byte(3)"
name: "ppe_byte"
section: "3"
letter: "p"
url: "/docs/linux/man/3-ppe_byte/"
description: "PPE_byte – generate 'parallel poll enable' command byte"
---

<p>PPE_byte – generate 'parallel poll enable' command byte</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gpib/ib.h&gt;
uint8_t PPE_byte(unsigned int dio_line, int sense);</code></pre><h2>DESCRIPTION</h2>
<p>PPE_byte() returns a 'parallel poll enable' command byte corresponding to the <i>dio_line</i> and <i>sense</i> arguments. The <i>dio_line</i> (valid values are 1 through 8) specifies which dio line the device being configured should use to send back its parallel poll response. The <i>sense</i> argument specifies the polarity of the response. If <i>sense</i> is nonzero, then the specified dio line will be asserted to indicate that the 'individual status bit' (or 'ist') is 1. If <i>sense</i> is zero, then the specified dio line will be asserted when ist is zero.</p> <h2>RETURN VALUE</h2>
<p>The appropriate PPE command byte is returned.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2003-2006, 2008 Frank Mori Hess</p>
