---
title: "CFGn(3)"
name: "cfgn"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cfgn/"
description: "CFGn – generate 'configure n meters' command byte"
---

<p>CFGn – generate 'configure n meters' command byte</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gpib/ib.h&gt;
uint8_t CFGn(unsigned int num_meters);</code></pre><h2>DESCRIPTION</h2>
<p>CFGn() returns a 'configure n meters' command byte corresponding to the <i>num_meters</i> argument. <i>num_meters</i> (valid values are 1 through 15) specifies how many meters of cable are in your system. This is necessary in before high speed non-interlocked handshaking (a.k.a. HS488) can be used on the bus. The CFGn command byte must be preceded by a CFE command byte to take effect.</p> <h2>RETURN VALUE</h2>
<p>The appropriate CFGn command byte is returned.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2003-2006, 2008 Frank Mori Hess</p>
