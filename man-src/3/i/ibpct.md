---
title: "ibpct(3)"
name: "ibpct"
section: "3"
letter: "i"
url: "/docs/linux/man/3-ibpct/"
description: "ibpct – pass control (board)"
---

<p>ibpct – pass control (board)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gpib/ib.h&gt;
int ibpct(int ud);</code></pre><h2>DESCRIPTION</h2>
<p>ibpct() passes control to the device specified by the device descriptor <i>ud</i>. The device becomes the new controller-in-charge.</p> <h2>RETURN VALUE</h2>
<p>The value of ibsta is returned.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2003-2006, 2008 Frank Mori Hess</p>
