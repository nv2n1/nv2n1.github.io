---
title: "EnableRemote(3)"
name: "enableremote"
section: "3"
letter: "e"
url: "/docs/linux/man/3-enableremote/"
description: "EnableRemote – put devices into remote mode."
---

<p>EnableRemote – put devices into remote mode.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gpib/ib.h&gt;
void EnableRemote(int board_desc, const Addr4882_t addressList[]);</code></pre><h2>DESCRIPTION</h2>
<p>EnableRemote() asserts the REN (remote enable) line, and addresses all of the devices in the <i>addressList</i> array as listeners (causing them to enter remote mode). The board must be system controller.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2003-2006, 2008 Frank Mori Hess</p>
