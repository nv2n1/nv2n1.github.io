---
title: "ibrsv2(3)"
name: "ibrsv2"
section: "3"
letter: "i"
url: "/docs/linux/man/3-ibrsv2/"
description: "ibrsv2 – request service (board)"
---

<p>ibrsv2 – request service (board)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gpib/ib.h&gt;
int ibrsv2(int ud, int status_byte, int new_reason_for_request);</code></pre><h2>DESCRIPTION</h2>
<p>The serial poll response byte of the board specified by the board descriptor <i>ud</i> is set to <i>status_byte</i>. A service request may be generated, cleared, or left unaffected depending on the values of MSS (bit 6 in <i>status_byte</i>) and <i>new_reason_for_request</i>.</p>
<p>There are three valid possibilities for MSS and <i>new_reason_for_request</i>. If MSS is 1 and <i>new_reason_for_request</i> is nonzero, then the IEEE 488.2 local message &quot;reqt&quot; will be set true. reqt sets local message &quot;rsv&quot; true which in turn causes the board to request service by asserting the SRQ line. If the MSS bit is 0 and <i>new_reason_for_request</i> is also 0, then the &quot;reqf&quot; message will be set true, causing rsv to clear and the board to stop requesting service. Finally, if MSS is 1 and <i>new_reason_for_request</i> is 0, then ibrsv2 will have no effect on the service request state (it will only update the status byte). The fourth possibility of MSS is 0 (which implies no service request) and <i>new_reason_for_request</i> is nonzero (which implies there is a service request) is contradictory and will be rejected with an EARG error.</p>
<p>Boards will also automatically stop requesting service when they are serial polled by the controller.</p>
<p>This function follows the preferred implementation technique described in IEEE 488.2 section 11.3.3.4.1. It can be used to avoid the spurious requests for service that ibrsv() is prone to. However, not all drivers/hardware implement support for this function. In such a case, this function may result in a ECAP error, and you will have to fall back on using the simpler ibrsv().</p>
<p>If you are implementing a 488.2 device, this function should be called every time either the status byte changes, or the service request enable register changes. The value for <i>new_reason_for_request</i> may be calculated from:</p>
 <pre>	new_reason_for_request = (status_byte &amp;	service_request_enable) &amp;
	~(old_status_byte &amp; old_service_request_enable);
	</pre>  <h2>RETURN VALUE</h2>
<p>The value of ibsta is returned.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2003-2006, 2008 Frank Mori Hess</p>
