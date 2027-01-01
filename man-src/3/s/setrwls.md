---
title: "SetRWLS(3)"
name: "setrwls"
section: "3"
letter: "s"
url: "/docs/linux/man/3-setrwls/"
description: "SetRWLS – put devices into remote with lockout state"
---

<p>SetRWLS – put devices into remote with lockout state</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gpib/ib.h&gt;
void SetRWLS(int board_desc, const Addr4882_t addressList[]);</code></pre><h2>DESCRIPTION</h2>
<p>SetRWLS() asserts the 'remote enable' bus line, addresses the devices in the <i>addressList</i> array as listeners, then sends the LLO command byte. The devices addressed as listener will be put into RWLS (remote with lockout state), and all other devices will enter LWLS (local with lockout state). Local lockout means the remote/local mode of devices cannot be changed though the devices' front-panel controls. Unasserting the REN line should bring the devices out of the lockout state.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2003-2006, 2008 Frank Mori Hess</p>
