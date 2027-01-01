---
title: "ibeot(3)"
name: "ibeot"
section: "3"
letter: "i"
url: "/docs/linux/man/3-ibeot/"
description: "ibeot – assert EOI with last data byte (board or device)"
---

<p>ibeot – assert EOI with last data byte (board or device)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gpib/ib.h&gt;
int ibeot(int ud, int send_eoi);</code></pre><h2>DESCRIPTION</h2>
<p>If <i>send_eoi</i> is non-zero, then the EOI line will be asserted with the last byte sent by calls to ibwrt() and related functions.</p> <h2>RETURN VALUE</h2>
<p>The value of ibsta is returned.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2003-2006, 2008 Frank Mori Hess</p>
