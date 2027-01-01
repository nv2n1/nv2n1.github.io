---
title: "PassControl(3)"
name: "passcontrol"
section: "3"
letter: "p"
url: "/docs/linux/man/3-passcontrol/"
description: "PassControl – make device controller-in-charge"
---

<p>PassControl – make device controller-in-charge</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gpib/ib.h&gt;
void PassControl(int board_desc, const Addr4882_t address);</code></pre><h2>DESCRIPTION</h2>
<p>PassControl() causes the board specified by <i>board_desc</i> to pass control to the device specified by <i>address</i>. On success, the device becomes the new controller-in-charge.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2003-2006, 2008 Frank Mori Hess</p>
