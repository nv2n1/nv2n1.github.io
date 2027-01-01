---
title: "MTA(3)"
name: "mta"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mta/"
description: "MTA – generate 'my talk address' command byte"
---

<p>MTA – generate 'my talk address' command byte</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gpib/ib.h&gt;
uint8_t MTA(unsigned int address);</code></pre><h2>DESCRIPTION</h2>
<p>MTA() returns a 'my talk address' command byte corresponding to the <i>address</i> argument. The <i>address</i> may be between 0 and 30.</p> <h2>RETURN VALUE</h2>
<p>The appropriate MTA command byte is returned.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2003-2006, 2008 Frank Mori Hess</p>
