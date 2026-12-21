---
title: "tc-connmark(8)"
name: "tc-connmark"
section: "8"
letter: "t"
url: "/docs/linux/man/8-tc-connmark/"
description: "connmark – netfilter connmark retriever action"
---

<p>connmark – netfilter connmark retriever action</p> <h2>SYNOPSIS</h2>
<p>tc ... action connmark [ zone u16_zone_index ] [ CONTROL ] [ index u32_index ]</p><p>CONTROL := { reclassify | pipe | drop | continue | ok }</p><h2>DESCRIPTION</h2>
<p>The connmark action is used to restore the connection's mark value into the packet's fwmark.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>zone</b><i> u16_zone_index</i></dt> 
<dd>Specify the conntrack zone when doing conntrack lookups for packets. <i>u16_zone_index</i> is a 16bit unsigned decimal value.</dd> 
<dt><i>CONTROL</i></dt> 
<dd>How to continue after executing this action.</dd>
</dl> <dl> 
<dt><b>reclassify</b></dt> 
<dd>Restarts classification by jumping back to the first filter attached to this action's parent.</dd> 
<dt><b>pipe</b></dt> 
<dd>Continue with the next action, this is the default.</dd> 
<dt><b>drop</b></dt> 
 
<dt><b>shot</b></dt> 
<dd>Packet will be dropped without running further actions.</dd> 
<dt><b>continue</b></dt> 
<dd>Continue classification with next filter in line.</dd> 
<dt><b>pass</b></dt> 
<dd>Return to calling qdisc for packet processing. This ends the classification process.</dd>
</dl> <dl> 
<dt><b>index</b><i> u32_index </i></dt> 
<dd>Specify an index for this action in order to being able to identify it in later commands. <i>u32_index</i> is a 32bit unsigned decimal value.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-tc/">tc</a></b>(8)</p>
