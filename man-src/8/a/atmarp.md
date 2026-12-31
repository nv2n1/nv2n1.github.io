---
title: "atmarp(8)"
name: "atmarp"
section: "8"
letter: "a"
url: "/docs/linux/man/8-atmarp/"
description: "atmarp – administer classical IP over ATM connections"
---

<p>atmarp – administer classical IP over ATM connections</p> <h2>SYNOPSIS</h2>
<pre><code>atmarp -a
atmarp -c [[atm]number]
atmarp -q ip_addr [qos qos] [sndbuf bytes]
atmarp -s ip_addr [itf.]vpi.vci [qos qos] [sndbuf bytes] [temp] [pub] [null]
atmarp -s ip_addr atm_addr [qos qos] [sndbuf bytes] [temp] [pub] [arpsrv]
atmarp -d ip_addr [arpsrv]
atmarp -V</code></pre><h2>DESCRIPTION</h2>
<p><b>atmarp</b> is used to maintain the ATMARP table of the ATMARP demon. The table can be listed, new PVC and SVC entries can be added, and existing entries can be deleted. In addition to that, <b>atmarp</b> is also used to create new IP over ATM interfaces.</p>
<p>Note that the kernel has its own ATMARP table containing only entries for destinations to which a connection exists. The table of <b>atmarpd</b> can also contain currently unused entries.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-a</b></dt> 
<dd>list the current ATMARP table.</dd> 
<dt><b>-c</b></dt> 
<dd>create the specified IP interface. If the interface number is omitted, the operating system assigns the next free number and <b>atmarp</b> prints the resulting interface name (e.g. `atm0') on standard output.</dd> 
<dt><b>-q</b></dt> 
<dd>sets the QOS and the send buffer size to use as the default for all VCs generated for that IP network (<i>ip_addr</i> must be the address of the network).</dd> 
<dt><b>-s</b></dt> 
<dd>set up a PVC or create an SVC entry. The following options are recognized:</dd>
</dl> <dl> 
<dt><b>qos</b> <i>qos</i></dt> 
<dd>uses the specified quality of service (see <a href="/docs/linux/man/7-qos/">qos</a>(7) for the syntax). UBR at link speed is used by default.</dd> 
<dt><b>sndbuf</b> <i>bytes</i></dt> 
<dd>tries to set the send buffer to the specified number of bytes. A system default value is used if <b>sndbuf</b> is not specified.</dd> 
<dt><b>temp</b></dt> 
<dd>does not mark the entry as permanent, i.e. it will time out and then be removed.</dd> 
<dt><b>pub</b></dt> 
<dd>publishes the entry (only relevant for ATMARP server). ATMARP requests for entries not marked for publishing yield an ATMARP_NAK response.</dd> 
<dt><b>null</b></dt> 
<dd>uses NULL encapsulation instead of LLC/SNAP encapsulation on the PVC. This option is not available for SVCs, because the LLC/SNAP header is required to identify ATMARP packets. <b>null</b> also implies that the entry is permanent.</dd> 
<dt><b>arpsrv</b></dt> 
<dd>identifies the entry pointing to the ATMARP server. Note that the node acting as the ATMARP server must have no ATMARP server entry in its ATMARP table.</dd>
</dl> <dl> 
<dt><b>-d</b></dt> 
<dd>delete the specified ARP entry. In order to prevent accidental deletion of the ATMARP server entry, the <b>arpsrv</b> flag must be specified when deleting it.</dd>
</dl><dl> 
<dt><b>-V</b></dt> 
<dd>print the version number of <b>atmarp</b> on standard output and exit.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><b>/var/run/atmarpd.table</b></dt> 
<dd>ATMARP table</dd>
</dl> <h2>AUTHOR</h2>
<p>Werner Almesberger, EPFL ICA &lt;Werner.Almesberger@epfl.ch&gt;</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/8-atmarpd/">atmarpd</a>(8), clip(8), <a href="/docs/linux/man/7-qos/">qos</a>(7)</p>
