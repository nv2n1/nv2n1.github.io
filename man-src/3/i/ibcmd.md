---
title: "ibcmd(3)"
name: "ibcmd"
section: "3"
letter: "i"
url: "/docs/linux/man/3-ibcmd/"
description: "ibcmd – write command bytes (board)"
---

<p>ibcmd – write command bytes (board)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gpib/ib.h&gt;
int ibcmd(int ud, const void *commands, long num_bytes);</code></pre><h2>DESCRIPTION</h2>
<p>ibcmd() writes the command bytes contained in the array <i>commands</i> to the bus. The number of bytes written from the array is specified by <i>num_bytes</i>. The <i>ud</i> argument is a board descriptor, and the board must be controller-in-charge. Most of the possible command bytes are declared as constants in the header files. In particular, the constants GTL, SDC, PPConfig, GET, TCT, LLO, DCL, PPU, SPE, SPD, UNL, UNT,and PPD are available. Additionally, the inline functions MTA(), MLA(), MSA(), and PPE_byte() are available for producing 'my talk address', 'my listen address', 'my secondary address', and 'parallel poll enable' command bytes respectively.</p>
<p>It is generally not necessary to call ibcmd(). It is provided for advanced users who want direct, low-level access to the GPIB bus.</p> <h2>RETURN VALUE</h2>
<p>The value of ibsta is returned.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2003-2006, 2008 Frank Mori Hess</p>
