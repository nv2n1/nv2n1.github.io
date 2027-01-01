---
title: "ibsic(3)"
name: "ibsic"
section: "3"
letter: "i"
url: "/docs/linux/man/3-ibsic/"
description: "ibsic – perform interface clear (board)"
---

<p>ibsic – perform interface clear (board)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gpib/ib.h&gt;
int ibsic(int ud);</code></pre><h2>DESCRIPTION</h2>
<p>ibsic() resets the GPIB bus by asserting the 'interface clear' (IFC) bus line for a duration of at least 100 microseconds. The board specified by <i>ud</i> must be the system controller in order to assert IFC. The interface clear causes all devices to untalk and unlisten, puts them into serial poll disabled state (don't worry, you will still be able to conduct serial polls), and the board becomes controller-in-charge.</p> <h2>RETURN VALUE</h2>
<p>The value of ibsta is returned.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2003-2006, 2008 Frank Mori Hess</p>
