---
title: "ibppc(3)"
name: "ibppc"
section: "3"
letter: "i"
url: "/docs/linux/man/3-ibppc/"
description: "ibppc – parallel poll configure (board or device)"
---

<p>ibppc – parallel poll configure (board or device)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gpib/ib.h&gt;
int ibppc(int ud, int configuration);</code></pre><h2>DESCRIPTION</h2>
<p>Configures the parallel poll response of the device or board specified by <i>ud</i>. The <i>configuration</i> should either be set to the 'PPD' constant to disable parallel poll responses, or set to the return value of the PPE_byte() inline function to enable and configure the parallel poll response.</p>
<p>If <i>ud</i> is a device descriptor then the device will be remotely configured by the controller.</p>
<p>If <i>ud</i> is a board descriptor then the board will be locally configured. Note, in order to do a local parallel poll configuration IbcPP2 must be set using ibconfig(). IEEE 488.2 prohibits local parallel poll configuration (IEEE 488.1 PP2 subset), requiring support for remote parallel poll configuration (IEEE 488.1 PP1 subset) instead.</p>
<p>After configuring the parallel poll response of devices on a bus, you may use ibrpp() to parallel poll the devices.</p> <h2>RETURN VALUE</h2>
<p>The value of ibsta is returned.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2003-2006, 2008 Frank Mori Hess</p>
