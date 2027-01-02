---
title: "NetPacket::IP(3)"
name: "netpacket-ip"
section: "3"
letter: "n"
url: "/docs/linux/man/3-netpacket-ip/"
description: "NetPacket::IP – Assemble and disassemble IP (Internet Protocol) packets."
---

<p>NetPacket::IP – Assemble and disassemble IP (Internet Protocol) packets.</p> <h2>VERSION</h2>
<p>version 1.8.0</p> <h2>SYNOPSIS</h2>
<pre><code>  use NetPacket::IP;
  $ip_obj = NetPacket::IP-&gt;decode($raw_pkt);
  $ip_pkt = NetPacket::IP-&gt;encode($ip_obj);
  $ip_data = NetPacket::IP::strip($raw_pkt);</code></pre><h2>DESCRIPTION</h2>
<p>&quot;NetPacket::IP&quot; provides a set of routines for assembling and disassembling packets using IP (Internet Protocol).</p> <h3>Methods</h3>
<dl> 
<dt>&quot;NetPacket::IP-&gt;decode([RAW PACKET])&quot;</dt> 
<dd>Decode the raw packet data given and return an object containing instance data. This method will quite happily decode garbage input. It is the responsibility of the programmer to ensure valid packet data is passed to this method.</dd> 
<dt>&quot;NetPacket::IP-&gt;encode()&quot;</dt> 
<dd>Return an IP packet encoded with the instance data specified. This will infer the total length of the packet automatically from the payload length and also adjust the checksum.</dd>
</dl> <h3>Functions</h3>
<dl> 
<dt>&quot;NetPacket::IP::strip([RAW PACKET])&quot;</dt> 
<dd>Return the encapsulated data (or payload) contained in the IP packet. This data is suitable to be used as input for other &quot;NetPacket::*&quot; modules. <p>This function is equivalent to creating an object using the decode() constructor and returning the &quot;data&quot; field of that object.</p> </dd>
</dl> <h3>Instance data</h3>
<p>The instance data for the &quot;NetPacket::IP&quot; object consists of the following fields.</p>
<dl> 
<dt>ver</dt> 
<dd>The IP version number of this packet.</dd> 
<dt>hlen</dt> 
<dd>The IP header length of this packet.</dd> 
<dt>flags</dt> 
<dd>The IP header flags for this packet.</dd> 
<dt>foffset</dt> 
<dd>The IP fragment offset for this packet.</dd> 
<dt>tos</dt> 
<dd>The type-of-service for this IP packet.</dd> 
<dt>len</dt> 
<dd>The length (including length of header) in bytes for this packet.</dd> 
<dt>id</dt> 
<dd>The identification (sequence) number for this IP packet.</dd> 
<dt>ttl</dt> 
<dd>The time-to-live value for this packet.</dd> 
<dt>proto</dt> 
<dd>The IP protocol number for this packet.</dd> 
<dt>cksum</dt> 
<dd>The IP checksum value for this packet.</dd> 
<dt>src_ip</dt> 
<dd>The source IP address for this packet in dotted-quad notation.</dd> 
<dt>dest_ip</dt> 
<dd>The destination IP address for this packet in dotted-quad notation.</dd> 
<dt>options</dt> 
<dd>Any IP options for this packet.</dd> 
<dt>data</dt> 
<dd>The encapsulated data (payload) for this IP packet.</dd>
</dl> <h3>Exports</h3>
<dl> 
<dt>default</dt> 
<dd>none</dd> 
<dt>exportable</dt> 
<dd>IP_PROTO_IP IP_PROTO_ICMP IP_PROTO_IGMP IP_PROTO_IPIP IP_PROTO_TCP IP_PROTO_UDP IP_VERSION_IPv4</dd> 
<dt>tags</dt> 
<dd>The following tags group together related exportable items.</dd>
</dl> <dl> 
<dt>&quot;:protos&quot;</dt> 
<dd>IP_PROTO_IP IP_PROTO_ICMP IP_PROTO_IGMP IP_PROTO_IPIP IP_PROTO_TCP IP_PROTO_UDP</dd> 
<dt>&quot;:versions&quot;</dt> 
<dd>IP_VERSION_IPv4</dd> 
<dt>&quot;:strip&quot;</dt> 
<dd>Import the strip function &quot;ip_strip&quot;.</dd> 
<dt>&quot;:ALL&quot;</dt> 
<dd>All the above exportable items.</dd>
</dl>  <h2>EXAMPLE</h2>
<p>The following script dumps IP frames by IP address and protocol to standard output.</p>

<pre>  #!/usr/bin/perl -w
  use strict;
  use Net::PcapUtils;
  use NetPacket::Ethernet qw(:strip);
  use NetPacket::IP;
  sub process_pkt {
      my ($user, $hdr, $pkt) = @_;
      my $ip_obj = NetPacket::IP-&gt;decode(eth_strip($pkt));
      print(&quot;$ip_obj-&gt;{src_ip}:$ip_obj-&gt;{dest_ip} $ip_obj-&gt;{proto}\n&quot;);
  }
  Net::PcapUtils::loop(\&amp;process_pkt, FILTER =&gt; 'ip');
</pre> <h2>TODO</h2>
<dl> 
<dt>IP option decoding - currently stored in binary form.</dt> 
 
<dt>Assembly of received fragments</dt> 

</dl> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2001 Tim Potter and Stephanie Wehner.</p>
<p>Copyright (c) 1995,1996,1997,1998,1999 ANU and CSIRO on behalf of the participants in the CRC for Advanced Computational Systems ('ACSys').</p>
<p>This module is free software. You can redistribute it and/or modify it under the terms of the Artistic License 2.0.</p>
<p>This program is distributed in the hope that it will be useful, but without any warranty; without even the implied warranty of merchantability or fitness for a particular purpose.</p> <h2>AUTHOR</h2>
<p>Tim Potter &lt;tpot@samba.org&gt;</p>
<p>Stephanie Wehner &lt;atrak@itsx.com&gt;</p>
