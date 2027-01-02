---
title: "NetPacket::Ethernet(3)"
name: "netpacket-ethernet"
section: "3"
letter: "n"
url: "/docs/linux/man/3-netpacket-ethernet/"
description: "NetPacket::Ethernet – Assemble and disassemble ethernet packets."
---

<p>NetPacket::Ethernet – Assemble and disassemble ethernet packets.</p> <h2>VERSION</h2>
<p>version 1.8.0</p> <h2>SYNOPSIS</h2>
<pre><code>  use NetPacket::Ethernet;
  $eth_obj = NetPacket::Ethernet-&gt;decode($raw_pkt);
  $eth_pkt = NetPacket::Ethernet-&gt;encode(params...);   # Not implemented
  $eth_data = NetPacket::Ethernet::strip($raw_pkt);</code></pre><h2>DESCRIPTION</h2>
<p>&quot;NetPacket::Ethernet&quot; provides a set of routines for assembling and disassembling packets using the Ethernet protocol.</p> <h3>Methods</h3>
<dl> 
<dt>&quot;NetPacket::Ethernet-&gt;decode([RAW PACKET])&quot;</dt> 
<dd>Decode the raw packet data given and return an object containing instance data. This method will quite happily decode garbage input. It is the responsibility of the programmer to ensure valid packet data is passed to this method.</dd> 
<dt>&quot;NetPacket::Ethernet-&gt;encode(param =&gt; value)&quot;</dt> 
<dd>Return an ethernet packet encoded with the instance data specified. Not implemented.</dd>
</dl> <h3>Functions</h3>
<dl> 
<dt>&quot;NetPacket::Ethernet::strip([RAW PACKET])&quot;</dt> 
<dd>Return the encapsulated data (or payload) contained in the ethernet packet. This data is suitable to be used as input for other &quot;NetPacket::*&quot; modules. <p>This function is equivalent to creating an object using the decode() constructor and returning the &quot;data&quot; field of that object.</p> </dd>
</dl> <h3>Instance data</h3>
<p>The instance data for the &quot;NetPacket::Ethernet&quot; object consists of the following fields.</p>
<dl> 
<dt>src_mac</dt> 
<dd>The source MAC address for the ethernet packet as a hex string.</dd> 
<dt>dest_mac</dt> 
<dd>The destination MAC address for the ethernet packet as a hex string.</dd> 
<dt>type</dt> 
<dd>The protocol type for the ethernet packet.</dd> 
<dt>data</dt> 
<dd>The payload for the ethernet packet.</dd>
</dl> <h3>Exports</h3>
<dl> 
<dt>default</dt> 
<dd>none</dd> 
<dt>exportable</dt> 
<dd>ETH_TYPE_IP ETH_TYPE_ARP ETH_TYPE_APPLETALK ETH_TYPE_SNMP ETH_TYPE_IPv6 ETH_TYPE_PPP</dd> 
<dt>tags</dt> 
<dd>The following tags group together related exportable items.</dd>
</dl> <dl> 
<dt>&quot;:types&quot;</dt> 
<dd>ETH_TYPE_IP ETH_TYPE_ARP ETH_TYPE_APPLETALK ETH_TYPE_SNMP ETH_TYPE_IPv6 ETH_TYPE_PPP</dd> 
<dt>&quot;:strip&quot;</dt> 
<dd>Import the strip function &quot;eth_strip&quot; which is an alias for &quot;NetPacket::Ethernet::strip&quot;</dd> 
<dt>&quot;:ALL&quot;</dt> 
<dd>All the above exportable items.</dd>
</dl>  <h2>EXAMPLE</h2>
<p>The following script dumps ethernet frames by mac address and protocol to standard output.</p>

<pre>  #!/usr/bin/perl -w
  use strict;
  use Net::PcapUtils;
  use NetPacket::Ethernet;
  sub process_pkt {
      my($arg, $hdr, $pkt) = @_;
      my $eth_obj = NetPacket::Ethernet-&gt;decode($pkt);
      print(&quot;$eth_obj-&gt;{src_mac}:$eth_obj-&gt;{dest_mac} $eth_obj-&gt;{type}\n&quot;);
  }
  Net::PcapUtils::loop(\&amp;process_pkt);
</pre> <h2>TODO</h2>
<dl> 
<dt>Implement encode() function</dt> 

</dl> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2001 Tim Potter and Stephanie Wehner.</p>
<p>Copyright (c) 1995,1996,1997,1998,1999 ANU and CSIRO on behalf of the participants in the CRC for Advanced Computational Systems ('ACSys').</p>
<p>This module is free software. You can redistribute it and/or modify it under the terms of the Artistic License 2.0.</p>
<p>This program is distributed in the hope that it will be useful, but without any warranty; without even the implied warranty of merchantability or fitness for a particular purpose.</p> <h2>AUTHOR</h2>
<p>Tim Potter &lt;tpot@samba.org&gt;</p>
