---
title: "SendLLO(3)"
name: "sendllo"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sendllo/"
description: "SendLLO – put devices into local lockout mode"
---

<p>SendLLO – put devices into local lockout mode</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gpib/ib.h&gt;
void SendLLO(int board_desc);</code></pre><h2>DESCRIPTION</h2>
<p>SendLLO() asserts the 'remote enable' bus line, then sends the LLO command byte. Any devices currently addressed as listener will be put into RWLS (remote with lockout state), and all other devices will enter LWLS (local with lockout state). Local lockout means the remote/local mode of devices cannot be changed though the devices' front-panel controls. Unasserting the REN line should bring the devices out of lockout state.</p>
<p>The SetRWLS() performs a similar function, except it lets you specify which devices you wish to address as listener before sending the LLO command.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2003-2006, 2008 Frank Mori Hess</p>
