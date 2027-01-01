---
title: "ibspb(3)"
name: "ibspb"
section: "3"
letter: "i"
url: "/docs/linux/man/3-ibspb/"
description: "ibspb – obtain length of serial poll bytes queue (device)"
---

<p>ibspb – obtain length of serial poll bytes queue (device)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gpib/ib.h&gt;
int ibspb(int ud, short *result);</code></pre><h2>DESCRIPTION</h2>
<p>ibspb() obtains the number of serial poll bytes queued for the device specified by <i>ud</i>. The number of queued serial poll bytes is stored in the location specified by <i>result</i>.</p>
<p>If automatic serial polling is enabled on the board controlling the device, the status byte is automatically read and queued whenever the device requests service. Automatic serial polling is controlled with ibconfig().</p>
<p>The queued status bytes are read with ibrsp().</p> <h2>RETURN VALUE</h2>
<p>The value of ibsta is returned.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2003-2006, 2008 Frank Mori Hess</p>
