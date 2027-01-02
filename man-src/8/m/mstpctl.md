---
title: "mstpctl(8)"
name: "mstpctl"
section: "8"
letter: "m"
url: "/docs/linux/man/8-mstpctl/"
description: "mstpctl – mstpd configuration"
---

<p>mstpctl – mstpd configuration</p> <h2>SYNOPSIS</h2>
<pre><code>mstpctl [command]</code></pre><h2>DESCRIPTION</h2>
<p><b>mstpctl</b> is used to configure Multiple Spanning Tree daemon (mstpd). MSTPCTL is used for configuring STP parameters on bridges which have user-space STP enabled. Currently, STP is disabled by default on the bridge. To enable user-space STP, configure &quot;brctl stp &lt;bridge&gt; on&quot; or &quot;ip link set &lt;bridge&gt; type bridge stp_state 1&quot; while ensuring that /sbin/bridge-stp kernel helper script will return success (0) for this operation.</p>
 <h2>SPANNING TREE PROTOCOL CONFIGURATION</h2>
<p><i>mstpctl(8)</i> can be used for configuring certain spanning tree protocol parameters. For an explanation of these parameters, see the IEEE 802.1D-2004 and 802.1Q-2005(-2011) standards.</p>
<p><b>mstpctl setmaxage &lt;bridge&gt; &lt;max_age&gt;</b> sets the &lt;bridge&gt;'s 'maximum age' to &lt;max_age&gt; seconds, default is 20.</p>
<p><b>mstpctl setfdelay &lt;bridge&gt; &lt;time&gt;</b> sets the &lt;bridge&gt;'s 'forward delay' to &lt;time&gt; seconds, default is 15.</p>
<p><b>mstpctl setmaxhops &lt;bridge&gt; &lt;max_hops&gt;</b> sets the &lt;bridge&gt;'s 'maximum hops' to &lt;max_hops&gt;, default is 20.</p>
<p><b>mstpctl setforcevers &lt;bridge&gt; {mstp|rstp|stp}</b> forces the &lt;bridge&gt; to use specific STP protocol version. mstp is the default.</p>
<p><b>mstpctl settxholdcount &lt;bridge&gt; &lt;tx_hold_count&gt;</b> sets the &lt;bridge&gt;'s 'transmit hold count' to &lt;tx_hold_count&gt;.</p>
<p><b>mstpctl settreeprio &lt;bridge&gt; &lt;mstid&gt; &lt;priority&gt;</b> set &lt;bridge&gt;'s priority for the tree with id = &lt;mstid&gt;, &lt;priority&gt; is between 0 and 15. Bridge priority affects bridge id, lowest priority bridge will be the (regional) root. Note that traditionally bridge priority is a multiple of 4096 and ranges from 0 to 15*4096 = 61440. mstpd is different - it throws out that useless &quot;multiple of 4096&quot; rule and expresses bridge priority in natural units (0-15). Default is 8.</p>
<p><b>mstpctl setportpathcost &lt;bridge&gt; &lt;port&gt; &lt;cost&gt;</b> sets the port cost of the &lt;port&gt; in &lt;bridge&gt; to &lt;cost&gt;. Default is 0 (= auto).</p>
<p><b>mstpctl setportadminedge &lt;bridge&gt; &lt;port&gt; {yes|no}</b> Enables/disables the admin edge state of the &lt;port&gt; in &lt;bridge&gt;, default is no.</p>
<p><b>mstpctl setportautoedge &lt;bridge&gt; &lt;port&gt; {yes|no}</b> Enables/disables the auto transition to/from edge state of the &lt;port&gt; in &lt;bridge&gt;, default is yes.</p>
<p><b>mstpctl setportp2p &lt;bridge&gt; &lt;port&gt; {yes|no|auto}</b> Enables/disables the point2point detection mode of the &lt;port&gt; in &lt;bridge&gt;, default is auto.</p>
<p><b>mstpctl setportrestrrole &lt;bridge&gt; &lt;port&gt; {yes|no}</b> Enables/disables the restrictions on the &lt;port&gt;'s ability to take root role in &lt;bridge&gt;, default is no (i.e. no restrictions on the port's role).</p>
<p><b>mstpctl setportrestrtcn &lt;bridge&gt; &lt;port&gt; {yes|no}</b> Enables/disables the restrictions on the &lt;port&gt;'s ability to propagate received topology change notification in &lt;bridge&gt;, default is no (i.e. no restrictions on the TCN propagation).</p>
<p><b>mstpctl setbpduguard &lt;bridge&gt; &lt;port&gt; {yes|no}</b> Enables/disables the bpduguard configuration of the &lt;port&gt; in &lt;bridge&gt;, default is no.</p>
<p><b>mstpctl settreeportprio &lt;bridge&gt; &lt;port&gt; &lt;mstid&gt; &lt;priority&gt;</b> sets the &lt;port&gt;'s priority in &lt;bridge&gt; to &lt;priority&gt; for the MSTI with id = &lt;mstid&gt;. The priority value is a number between 0 and 15. Note that traditionally port priority is a multiple of 16 and ranges from 0 to 15*16 = 240. mstpd is different - it throws out that useless &quot;multiple of 16&quot; rule and expresses port priority in natural units (0-15). Default is 8.</p>
<p><b>mstpctl sethello &lt;bridge&gt; &lt;time&gt;</b> sets the &lt;bridge&gt;'s 'hello time' to &lt;time&gt; seconds, default is 2.</p>
<p><b>mstpctl setageing &lt;bridge&gt; &lt;time&gt;</b> sets the ethernet (MAC) address ageing &lt;time&gt;, in seconds, for the &lt;bridge&gt;. Used only when protocol version is forced to STP, default is 300s. Note that this parameter differs from the other ones: it is only informational parameter. By setting it in the mstpd one do not change the real bridge's Ageing Time; it is supposed to be set as information to the mstpd that real Ageing Time in the real bridge was changed.</p>
<p><b>mstpctl setportnetwork &lt;bridge&gt; &lt;port&gt; {yes|no}</b> Enables/disables the bridge assurance capability for a &lt;port&gt; in &lt;bridge&gt;, default is no.</p>
<p><b>mstpctl setportbpdufilter &lt;bridge&gt; &lt;port&gt; {yes|no}</b> Enables/disables the BPDU filter capability for a port &lt;port&gt; in bridge &lt;bridge&gt;, i.e. discard any ingress BPDUs and do not issue any BPDUs for this port. The default is no.</p>
 <h2>SPANNING TREE PROTOCOL SHOW COMMANDS</h2>
<p><b>mstpctl showbridge [&lt;bridge&gt;]</b> will show information of the &lt;bridge&gt;'s CIST instance. If &lt;bridge&gt; parameter is omitted - shows info for all bridges.</p>
<p><b>mstpctl showport &lt;bridge&gt; [&lt;port&gt;]</b> will show short (one-line) information about the &lt;port&gt; of the &lt;bridge&gt;'s CIST instance. If &lt;port&gt; parameters is omitted - shows info for all ports.</p>
<p><b>mstpctl showportdetail &lt;bridge&gt; [&lt;port&gt;]</b> will show detailed information about the &lt;port&gt; of the &lt;bridge&gt;'s CIST instance. If &lt;port&gt; parameters is omitted - shows info for all ports.</p>
<p><b>mstpctl showtree &lt;bridge&gt; &lt;mstid&gt;</b> will show information of the &lt;bridge&gt;'s MST instance with id = &lt;mstid&gt;.</p>
<p><b>mstpctl showtreeport &lt;bridge&gt; &lt;port&gt; &lt;mstid&gt;</b> will show detailed information about the &lt;port&gt; of the &lt;bridge&gt;'s MST instance with id = &lt;mstid&gt;.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-brctl/">brctl</a>(8)</b> <b><a href="/docs/linux/man/8-ip/">ip</a>(8)</b></p>
 <h2>AUTHOR</h2>
<p>The source code for mstpctl was written by Vitalii Demianets &lt;dvitasgs@gmail.com&gt;. This manpage was written by Satish Ashok &lt;sashok@cumulusnetworks.com&gt; based on <b><a href="/docs/linux/man/8-brctl/">brctl</a></b>(8).</p>
