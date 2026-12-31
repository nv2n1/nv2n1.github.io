---
title: "atmdump(8)"
name: "atmdump"
section: "8"
letter: "a"
url: "/docs/linux/man/8-atmdump/"
description: "atmdump – capture or generate ATM cells"
---

<p>atmdump – capture or generate ATM cells</p> <h2>SYNOPSIS</h2>
<pre><code>atmdump [-i] [ -t type [-g gfc] [-c] ] [itf.]vpi.vci</code></pre><h2>DESCRIPTION</h2>
<p><b>atmdump</b> captures or generates single ATM cells (&quot;AAL0&quot;). When capturing cells, a time stamp, the cell header contents, and a hex dump of the cell payload are shown. When sending cells, the payload type, the generic flow control (GFC), and the cell loss priority (CLP) can be set.</p>
<p>In both modes of operation, the interface number, the VPI, and the VCI have to be specified.</p>
<p>When sending, <b>atmdump</b> expects the cell payload on standard input. If only less than 48 bytes can be read, the remaining space is padded with zero bytes.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-i</b></dt> 
<dd>displays timestamps as the interval since the last cell reception. By default, the absolute time is displayed. This options is ignored in transmit mode.</dd> 
<dt><b>-t </b><i>type</i><b></b></dt> 
<dd>selects transmit mode and specifies the payload type. A list of valid payload type numbers can be obtained by invoking <b>atmdump</b> without any arguments.</dd> 
<dt><b>-g </b><i>gfc</i><b></b></dt> 
<dd>specifies the value of the GFC field. <i>gfc</i> has to be in the range from 0 to 15, default is zero.</dd> 
<dt><b>-c</b></dt> 
<dd>sets the cell loss priority flag, indicating low priority. By default, CLP is not set.</dd>
</dl> <h2>RESTRICTIONS</h2>
<p>Some device drivers may not pass OAM cells transparently.</p> <h2>AUTHOR</h2>
<p>Werner Almesberger, EPFL ICA &lt;Werner.Almesberger@epfl.ch&gt;</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/8-atmdiag/">atmdiag</a>(8), clip(8), sonetdiag(8)</p>
