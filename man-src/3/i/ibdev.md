---
title: "ibdev(3)"
name: "ibdev"
section: "3"
letter: "i"
url: "/docs/linux/man/3-ibdev/"
description: "ibdev – open a device (device)"
---

<p>ibdev – open a device (device)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gpib/ib.h&gt;
int ibdev(int board_index, int pad, int sad, int timeout, int send_eoi, int eos);</code></pre><h2>DESCRIPTION</h2>
<p>ibdev() is used to obtain a device descriptor, which can then be used by other functions in the library. The argument <i>board_index</i> specifies which GPIB interface board the device is connected to. The <i>pad</i> and <i>sad</i> arguments specify the GPIB address of the device to be opened (see ibpad() and ibsad()). The timeout for io operations is specified by <i> timeout </i> (see ibtmo()). If <i>send_eoi</i> is nonzero, then the EOI line will be asserted with the last byte sent during writes (see ibeot()). Finally, the <i>eos</i> argument specifies the end-of-string character and whether or not its reception should terminate reads (see ibeos()). To suppress error messages printed to stderr by ibdev() set the environment variable IB_NO_ERROR before calling the routine.</p> <h2>RETURN VALUE</h2>
<p>If sucessful, returns a (non-negative) device descriptor. On failure, -1 is returned.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2003-2006, 2008 Frank Mori Hess</p>
