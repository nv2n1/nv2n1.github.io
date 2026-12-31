---
title: "esi(8)"
name: "esi"
section: "8"
letter: "e"
url: "/docs/linux/man/8-esi/"
description: "esi – get or set the end system identifier (ESI)"
---

<p>esi – get or set the end system identifier (ESI)</p> <h2>SYNOPSIS</h2>
<pre><code>esi [itf]
esi [-f] esi [itf]
esi -V</code></pre><h2>DESCRIPTION</h2>
<p><b>esi</b> is used to show or set the end system identifier (ESI, a unique six-byte number corresponding to the MAC address of LAN technologies like Ethernet) of an ATM interface. If the interface number <i>itf</i> is omitted, interface 0 is used by default. The <i>esi</i> argument is a string of twelve hex digits.</p>
<p>Only the ESI stored in the kernel is accessed; <b>esi</b> does not change the ESI stored on the NIC. If a non-zero ESI is already set on an interface, the <b>-f</b> option has to be used to overwrite it.</p>
<p>Note that ESI changes are not automatically propagated throughout the system, e.g. to <b>ilmid</b>. <b>esi</b> should therefore be used early during system initialization.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-f</b></dt> 
<dd>force overwriting an existing ESI.</dd> 
<dt><b>-V</b></dt> 
<dd>print version number of <b>esi</b> on standard output and exit.</dd>
</dl> <h2>AUTHOR</h2>
<p>Werner Almesberger, EPFL ICA &lt;Werner.Almesberger@epfl.ch&gt;</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/8-ilmid/">ilmid</a>(8)</p>
