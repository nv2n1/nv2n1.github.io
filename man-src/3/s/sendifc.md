---
title: "SendIFC(3)"
name: "sendifc"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sendifc/"
description: "SendIFC – perform interface clear"
---

<p>SendIFC – perform interface clear</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gpib/ib.h&gt;
void SendIFC(int board_desc);</code></pre><h2>DESCRIPTION</h2>
<p>SendIFC() resets the GPIB bus by asserting the 'interface clear' (IFC) bus line for a duration of at least 100 microseconds. The board specified by <i>board_desc</i> must be the system controller in order to assert IFC. The interface clear causes all devices to untalk and unlisten, puts them into serial poll disabled state (don't worry, you will still be able to conduct serial polls), and the board becomes controller-in-charge.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2003-2006, 2008 Frank Mori Hess</p>
