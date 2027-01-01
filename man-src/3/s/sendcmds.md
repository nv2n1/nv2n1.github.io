---
title: "SendCmds(3)"
name: "sendcmds"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sendcmds/"
description: "SendCmds – write command bytes onto bus"
---

<p>SendCmds – write command bytes onto bus</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gpib/ib.h&gt;
void SendCmds(int board_desc, const void *cmds, long count);</code></pre><h2>DESCRIPTION</h2>
<p>SendCmds() writes <i>count</i> command byte onto the the GPIB bus from the array <i>cmds</i>.</p>
<p>It is generally not necessary to call SendCmds(). It is provided for advanced users who want direct, low-level access to the GPIB bus.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2003-2006, 2008 Frank Mori Hess</p>
