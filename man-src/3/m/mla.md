---
title: "MLA(3)"
name: "mla"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mla/"
description: "MLA – generate 'my listen address' command byte"
---

<p>MLA – generate 'my listen address' command byte</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gpib/ib.h&gt;
uint8_t MLA(unsigned int address);</code></pre><h2>DESCRIPTION</h2>
<p>MLA() returns a 'my listen address' command byte corresponding to the <i>address</i> argument. The <i>address</i> may be between 0 and 30.</p> <h2>RETURN VALUE</h2>
<p>The appropriate MLA command byte is returned.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2003-2006, 2008 Frank Mori Hess</p>
