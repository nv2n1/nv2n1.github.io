---
title: "tc-skbmod(8)"
name: "tc-skbmod"
section: "8"
letter: "t"
url: "/docs/linux/man/8-tc-skbmod/"
description: "skbmod – user-friendly packet editor action"
---

<p>skbmod – user-friendly packet editor action</p> <h2>SYNOPSIS</h2>
<p>tc ... action skbmod { set SETTABLE | swap SWAPPABLE | ecn } [ CONTROL ] [ index INDEX ]</p><p>SETTABLE := [ dmac DMAC ] [ smac SMAC ] [ etype ETYPE ]</p><p>SWAPPABLE := mac</p><p>CONTROL := { reclassify | pipe | drop | shot | continue | pass }</p><h2>DESCRIPTION</h2>
<p>The <b>skbmod</b> action is intended as a usability upgrade to the existing <b>pedit</b> action. Instead of having to manually edit 8-, 16-, or 32-bit chunks of an ethernet header, <b>skbmod</b> allows complete substitution of supported elements. Action must be one of <b>set</b>, <b>swap</b> and <b>ecn</b>. <b>set</b> and <b>swap</b> only affect Ethernet packets, while <b>ecn</b> only affects IP packets.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>dmac</b><i> DMAC</i></dt> 
<dd>Change the destination mac to the specified address.</dd> 
<dt><b>smac</b><i> SMAC</i></dt> 
<dd>Change the source mac to the specified address.</dd> 
<dt><b>etype</b><i> ETYPE</i></dt> 
<dd>Change the ethertype to the specified value.</dd> 
<dt><b>mac</b></dt> 
<dd>Used to swap mac addresses.</dd> 
<dt><b>ecn</b></dt> 
<dd>Used to mark ECN Capable Transport (ECT) IP packets as Congestion Encountered (CE). Does not affect Non ECN-Capable Transport (Non-ECT) packets.</dd> 
<dt><i>CONTROL</i></dt> 
<dd>The following keywords allow one to control how the tree of qdisc, classes, filters and actions is further traversed after this action.</dd>
</dl> <dl> 
<dt><b>reclassify</b></dt> 
<dd>Restart with the first filter in the current list.</dd> 
<dt><b>pipe</b></dt> 
<dd>Continue with the next action attached to the same filter.</dd> 
<dt><b>drop</b></dt> 
 
<dt><b>shot</b></dt> 
<dd>Drop the packet.</dd> 
<dt><b>continue</b></dt> 
<dd>Continue classification with the next filter in line.</dd> 
<dt><b>pass</b></dt> 
<dd>Finish classification process and return to calling qdisc for further packet processing. This is the default.</dd>
</dl> <h2>EXAMPLES</h2>
<p>To start, observe the following filter with a pedit action:</p>
 <pre>tc filter add dev eth1 parent 1: protocol ip prio 10 \
	u32 match ip protocol 1 0xff flowid 1:2 \
	action pedit munge offset -14 u8 set 0x02 \
	munge offset -13 u8 set 0x15 \
	munge offset -12 u8 set 0x15 \
	munge offset -11 u8 set 0x15 \
	munge offset -10 u16 set 0x1515 \
	pipe
</pre> <p>Using the skbmod action, this command can be simplified to:</p>
 <pre>tc filter add dev eth1 parent 1: protocol ip prio 10 \
	u32 match ip protocol 1 0xff flowid 1:2 \
	action skbmod set dmac 02:15:15:15:15:15 \
	pipe
</pre> <p>Complexity will increase if source mac and ethertype are also being edited as part of the action. If all three fields are to be changed with skbmod:</p>
 <pre>tc filter add dev eth5 parent 1: protocol ip prio 10 \
	u32 match ip protocol 1 0xff flowid 1:2 \
	action skbmod \
	set etype 0xBEEF \
	set dmac 02:12:13:14:15:16 \
	set smac 02:22:23:24:25:26
</pre> <p>To swap the destination and source mac addresses in the Ethernet header:</p>
 <pre>tc filter add dev eth3 parent 1: protocol ip prio 10 \
	u32 match ip protocol 1 0xff flowid 1:2 \
	action skbmod \
	swap mac
</pre> <p>Finally, to mark the CE codepoint in the IP header for ECN Capable Transport (ECT) packets:</p>
 <pre>tc filter add dev eth0 parent 1: protocol ip prio 10 \
	u32 match ip protocol 1 0xff flowid 1:2 \
	action skbmod \
	ecn
</pre> <p>Only one of <b>set</b>, <b>swap</b> and <b>ecn</b> shall be used in a single command. Trying to use more than one of them in a single command is considered undefined behavior; pipe multiple commands together instead.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-tc/">tc</a></b>(8), <b><a href="/docs/linux/man/8-tc-u32/">tc-u32</a></b>(8), <b><a href="/docs/linux/man/8-tc-pedit/">tc-pedit</a></b>(8)</p>
