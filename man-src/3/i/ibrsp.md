---
title: "ibrsp(3)"
name: "ibrsp"
section: "3"
letter: "i"
url: "/docs/linux/man/3-ibrsp/"
description: "ibrsp – read status byte / serial poll (device)"
---

<p>ibrsp – read status byte / serial poll (device)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gpib/ib.h&gt;
int ibrsp(int ud, char *result);</code></pre><h2>DESCRIPTION</h2>
<p>ibrsp() obtains the status byte from the device specified by <i>ud</i>. The status byte is stored in the location specified by <i>result</i>.</p>
<p>If automatic serial polling is enabled on the board controlling the device, the status byte is automatically read and queued whenever the device requests service. If the status byte queue is not empty <b>ibrsp()</b> obtains the status byte information from the queue. If the queue is empty the status byte is obtained by serial polling the device. Automatic serial polling is controlled with ibconfig(). The contents of the status byte returned in <i>result</i> are device specific. Refer to the device manufacturer's documentation for details. For devices conforming to the IEEE488.1 or 2 specification the bits defined in the table below are available if enabled in the device's Status Byte Enable register.</p>
<p><b>Table 10. Standard IEEE.488 GPIB status byte bits</b></p>
<table border="1" style="border-style: solid;"> <tr> <td><b>constant</b></td> <td><b>value</b></td> <td><b>description</b></td> </tr> <tr> <td>IbStbRQS</td> <td>0x40</td> <td>The request service bit is set when device asserts 	 RQS. It is cleared by serial polling the 	 device. Supported by devices conforming to IEEE 488.1 or 	 IEEE 488.2.</td> </tr> <tr> <td>IbStbESB</td> <td>0x20</td> <td>The event-status bit is set when there are one or more 	 bits set in the device's Standard Event Status Register. It 	 is cleared by reading the Standard Event Status Register. 	 For devices conforming to IEEE 488.2 only.</td> </tr> <tr> <td>IbStbMAV</td> <td>0x10</td> <td>The message available bit indicates whether or not the 	 device's data output queue is empty. Whenever the device has 	 data available, this bit will be set. It is cleared when the 	 output queue is empty. The queue is emptied by reading data 	 from the device with 	 ibrd() for 	 example. For devices conforming to IEEE 488.2 only.</td> </tr>
</table>
 <h2>RETURN VALUE</h2>
<p>The value of <br/> ibsta is returned.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2003-2006, 2008 Frank Mori Hess</p>
