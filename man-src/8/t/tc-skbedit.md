---
title: "tc-skbedit(8)"
name: "tc-skbedit"
section: "8"
letter: "t"
url: "/docs/linux/man/8-tc-skbedit/"
description: "skbedit – SKB editing action"
---

<p>skbedit – SKB editing action</p> <h2>SYNOPSIS</h2>
<pre><code>tc ... action skbedit [ queue_mapping
    QUEUE_MAPPING ] [ priority PRIORITY ] [ mark
    MARK[/MASK] ] [ ptype PTYPE ] [
    inheritdsfield ]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>skbedit</b> action allows one to change a packet's associated meta data. It complements the <b>pedit</b> action, which in turn allows one to change parts of the packet data itself.</p>
<p>The most unique feature of <b>skbedit</b> is its ability to decide over which queue of an interface with multiple transmit queues the packet is to be sent out. The number of available transmit queues is reflected by sysfs entries within <i>/sys/class/net/&lt;interface&gt;/queues</i> with name <i>tx-N</i> (where <i>N</i> is the actual queue number).</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>queue_mapping</b><i> QUEUE_MAPPING</i></dt> 
<dd>Override the packet's transmit queue. Useful when applied to packets transmitted over MQ-capable network interfaces. <i>QUEUE_MAPPING</i> is an unsigned 16bit value in decimal format.</dd> 
<dt><b>priority</b><i> PRIORITY</i></dt> 
<dd>Override the packet classification decision. <i>PRIORITY</i> is either <b>root</b>, <b>none</b> or a hexadecimal major class ID optionally followed by a colon (<b>:</b>) and a hexadecimal minor class ID.</dd> 
<dt><b>mark</b><i> MARK[<b>/</b><i>MASK]</i></i></dt> 
<dd>Change the packet's firewall mark value. <i>MARK</i> is an unsigned 32bit value in automatically detected format (i.e., prefix with '<b>0x</b>' for hexadecimal interpretation, etc.). <i>MASK</i> defines the 32-bit mask selecting bits of mark value. Default is 0xffffffff.</dd> 
<dt><b>ptype</b><i> PTYPE</i></dt> 
<dd>Override the packet's type. Useful for setting packet type to host when needing to allow ingressing packets with the wrong MAC address but correct IP address. <i>PTYPE</i> is one of: host, otherhost, broadcast, multicast</dd> 
<dt><b>inheritdsfield</b></dt> 
<dd>Override the packet classification decision, and any value specified with <b>priority</b>, using the information stored in the Differentiated Services Field of the IPv6/IPv4 header (RFC2474).</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-tc/">tc</a></b>(8), <b><a href="/docs/linux/man/8-tc-pedit/">tc-pedit</a></b>(8)</p>
