---
title: "MSA(3)"
name: "msa"
section: "3"
letter: "m"
url: "/docs/linux/man/3-msa/"
description: "MSA – generate 'my secondary address' command byte"
---

<p>MSA – generate 'my secondary address' command byte</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gpib/ib.h&gt;
uint8_t MSA(unsigned int address);</code></pre><h2>DESCRIPTION</h2>
<p>MSA() returns a 'my secondary address' command byte corresponding to the <i>address</i> argument. The <i>address</i> may be between 0 and 31. This macro is also useful for mangling secondary addresses from the 'real' values between 0 and 31 to the range 0x60 to 0x7f used by most of the library's functions.</p> <h2>RETURN VALUE</h2>
<p>The appropriate MSA command byte is returned.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2003-2006, 2008 Frank Mori Hess</p>
