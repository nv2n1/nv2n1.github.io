---
title: "NetPacket::ARP(3)"
name: "netpacket-arp"
section: "3"
letter: "n"
url: "/docs/linux/man/3-netpacket-arp/"
description: "NetPacket::ARP – Assemble and disassemble ARP (Address Resolution Protocol) packets."
---

<p>NetPacket::ARP – Assemble and disassemble ARP (Address Resolution Protocol) packets.</p> <h2>VERSION</h2>
<p>version 1.8.0</p> <h2>SYNOPSIS</h2>
<pre><code>  use NetPacket::ARP;
  $tcp_obj = NetPacket::ARP-&gt;decode($raw_pkt);
  $tcp_pkt = NetPacket::ARP-&gt;encode(params...);   # Not implemented</code></pre><h2>DESCRIPTION</h2>
<p>&quot;NetPacket::ARP&quot; provides a set of routines for assembling and disassembling packets using ARP (Address Resolution Protocol).</p> <h3>Methods</h3>
<dl> 
<dt>&quot;NetPacket::ARP-&gt;decode([RAW PACKET])&quot;</dt> 
<dd>Decode the raw packet data given and return an object containing instance data. This method will quite happily decode garbage input. It is the responsibility of the programmer to ensure valid packet data is passed to this method.</dd> 
<dt>&quot;NetPacket::ARP-&gt;encode(param =&gt; value)&quot;</dt> 
<dd>Return a ARP packet encoded with the instance data specified. Not implemented.</dd>
</dl> <h3>Functions</h3>
<dl> 
<dt>&quot;NetPacket::ARP::strip([RAW PACKET])&quot;</dt> 
<dd>Return the encapsulated data (or payload) contained in the TCP packet. Since no payload data is encapulated in an ARP packet (only instance data), this function returns undef.</dd>
</dl> <h3>Instance data</h3>
<p>The instance data for the &quot;NetPacket::ARP&quot; object consists of the following fields.</p>
<dl> 
<dt>htype</dt> 
<dd>Hardware type.</dd> 
<dt>proto</dt> 
<dd>Protocol type.</dd> 
<dt>hlen</dt> 
<dd>Header length.</dd> 
<dt>plen</dt> 
<dd>Protocol length.</dd> 
<dt>opcode</dt> 
<dd>One of the following constants:</dd>
</dl> <ul> <li>ARP_OPCODE_REQUEST</li> <li>ARP_OPCODE_REPLY</li> <li>RARP_OPCODE_REQUEST</li> <li>RARP_OPCODE_REPLY</li>
</ul> 
<dl> 
<dt>sha</dt> 
<dd>Source hardware address.</dd> 
<dt>spa</dt> 
<dd>Source protocol address.</dd> 
<dt>tha</dt> 
<dd>Target hardware address.</dd> 
<dt>tpa</dt> 
<dd>Target protocol address.</dd>
</dl> <h3>Exports</h3>
<dl> 
<dt>default</dt> 
<dd>none</dd> 
<dt>exportable</dt> 
<dd>none</dd> 
<dt>tags</dt> 
<dd>The following tags group together related exportable items.</dd>
</dl> <dl> 
<dt>&quot;:ALL&quot;</dt> 
<dd>All the above exportable items.</dd>
</dl>  <h2>EXAMPLE</h2>
<p>Print out arp requests on the local network.</p>

<pre>  #!/usr/bin/perl -w
  use Net::PcapUtils;
  use NetPacket::Ethernet qw(:types);
  use NetPacket::ARP;
  sub process_pkt {
    my ($arg, $hdr, $pkt) = @_;
    my $eth_obj = NetPacket::Ethernet-&gt;decode($pkt);
    if ($eth_obj-&gt;{type} == ETH_TYPE_ARP) {
        my $arp_obj = NetPacket::ARP-&gt;decode($eth_obj-&gt;{data}, $eth_obj);
        print(&quot;source hw addr=$arp_obj-&gt;{sha}, &quot; .
              &quot;dest hw addr=$arp_obj-&gt;{tha}\n&quot;);
    }
  }
</pre>
<p>Net::PcapUtils::loop(\&amp;process_pkt);</p> <h2>TODO</h2>
<dl> 
<dt>Implement <b>encode()</b> function</dt> 
 
<dt>Does this work for protocols other than IP? Need to read RFC.</dt> 
 
<dt>Example is a bit silly</dt> 

</dl> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2001 Tim Potter.</p>
<p>Copyright (c) 1995,1996,1997,1998,1999 ANU and CSIRO on behalf of the participants in the CRC for Advanced Computational Systems ('ACSys').</p>
<p>This module is free software. You can redistribute it and/or modify it under the terms of the Artistic License 2.0.</p>
<p>This program is distributed in the hope that it will be useful, but without any warranty; without even the implied warranty of merchantability or fitness for a particular purpose.</p> <h2>AUTHOR</h2>
<p>Tim Potter &lt;tpot@samba.org&gt;</p>
