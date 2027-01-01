---
title: "ibstop(3)"
name: "ibstop"
section: "3"
letter: "i"
url: "/docs/linux/man/3-ibstop/"
description: "ibstop – abort asynchronous i/o operation (board or device)"
---

<p>ibstop – abort asynchronous i/o operation (board or device)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gpib/ib.h&gt;
int ibstop(int ud);</code></pre><h2>DESCRIPTION</h2>
<p>ibstop() aborts an asynchronous i/o operation (for example, one started with ibcmda(), ibrda(), or ibwrta()).</p>
<p>The return value of ibstop() is counter-intuitive. On successfully aborting an asynchronous operation, the ERR bit is set in ibsta, and iberr is set to EABO. If the ERR bit is not set in ibsta, then there was no asynchronous i/o operation in progress. If the function failed, the ERR bit will be set and iberr will be set to some value other than EABO.</p> <h2>RETURN VALUE</h2>
<p>The value of ibsta is returned.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2003-2006, 2008 Frank Mori Hess</p>
