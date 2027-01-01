---
title: "ibln(3)"
name: "ibln"
section: "3"
letter: "i"
url: "/docs/linux/man/3-ibln/"
description: "ibln – check if listener is present (board or device)"
---

<p>ibln – check if listener is present (board or device)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gpib/ib.h&gt;
int ibln(int ud, int pad, int sad, short *found_listener);</code></pre><h2>DESCRIPTION</h2>
<p>ibln() checks for the presence of a device, by attempting to address it as a listener. <i>ud</i> specifies the GPIB interface board which should check for listeners. If <i>ud</i> is a device descriptor, then the device's access board is used.</p>
<p>The GPIB address to check is specified by the <i>pad</i> and <i>sad</i> arguments. <i>pad</i> specifies the primary address, 0 through 30 are valid values. <i>sad</i> gives the secondary address, and may be a value from 0x60 through 0x7f (96 through 127), or one of the constants NO_SAD or ALL_SAD. NO_SAD indicates that no secondary addressing is to be used, and ALL_SAD indicates that all secondary addresses should be checked.</p>
<p>If the board finds a listener at the specified GPIB address(es), then the variable specified by the pointer <i>found_listener</i> is set to a nonzero value. If no listener is found, the variable is set to zero.</p>
<p>The board must be controller-in-charge to perform this function. Also, it must have the capability to monitor the NDAC bus line (see iblines()).</p>
<p>This function has the additional effect of addressing the board as talker for the duration of the Find Listeners protocol, which is beyond what IEEE 488.2 specifies. This is done because some boards cannot reliably read the state of the NDAC bus line unless they are the talker. Being the talker causes the board's gpib transceiver to configure NDAC as an input, so its state can be reliably read from the bus through the transceiver.</p> <h2>RETURN VALUE</h2>
<p>The value of ibsta is returned.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2003-2006, 2008 Frank Mori Hess</p>
