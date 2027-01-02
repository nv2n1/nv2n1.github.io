---
title: "NetPacket::IPv6(3)"
name: "netpacket-ipv6"
section: "3"
letter: "n"
url: "/docs/linux/man/3-netpacket-ipv6/"
description: "NetPacket::IPv6 – Assemble and disassemble IPv6 (Internet Protocol version 6) packets."
---

<p>NetPacket::IPv6 – Assemble and disassemble IPv6 (Internet Protocol version 6) packets.</p> <h2>VERSION</h2>
<p>version 1.8.0</p> <h2>SYNOPSIS</h2>
<pre><code>  use NetPacket::IPv6;
  $ip_obj = NetPacket::IPv6-&gt;decode($raw_pkt);
  $ip_pkt = NetPacket::IPv6-&gt;encode($ip_obj);
  $ip_data = NetPacket::IPv6::strip($raw_pkt);</code></pre><h2>DESCRIPTION</h2>
<p>&quot;NetPacket::IPv6&quot; provides a set of routines for assembling and disassembling packets using IPv6 (Internet Protocol version 6).</p> <h3>Methods</h3>
<dl> 
<dt>&quot;NetPacket::IPv6-&gt;decode([RAW PACKET])&quot;</dt> 
<dd>Decode the raw packet data given and return an object containing instance data. This method will quite happily decode garbage input. It is the responsibility of the programmer to ensure valid packet data is passed to this method.</dd> 
<dt>&quot;NetPacket::IPv6-&gt;encode()&quot;</dt> 
<dd>Return an IPv6 packet encoded with the instance data specified. This will infer the total length of the packet automatically from the payload length and length of any extension headers.</dd> 
<dt>&quot;NetPacket::IPv6-&gt;pseudo_header([PACKET LENGTH], [PROTOCOL])&quot;</dt> 
<dd>Return an IPv6 &quot;pseudo-header&quot; suitable for computing checksums for certain upper-level protocols.</dd>
</dl> <h3>Functions</h3>
<dl> 
<dt>&quot;NetPacket::IPv6::strip([RAW PACKET])&quot;</dt> 
<dd>Return the encapsulated data (or payload) contained in the IPv6 packet. This data is suitable to be used as input for other &quot;NetPacket::*&quot; modules. <p>This function is equivalent to creating an object using the decode() constructor and returning the &quot;data&quot; field of that object.</p> </dd> 
<dt>NetPacket::IPv6::ipv6_extheader([TYPE])</dt> 
<dd>Return whether the IP protocol type is an IPv6 extension header.</dd>
</dl> <h3>Instance data</h3>
<p>The instance data for the &quot;NetPacket::IPv6&quot; object consists of the following fields.</p>
<dl> 
<dt>ver</dt> 
<dd>The IP version number of this packet.</dd> 
<dt>traffic_class</dt> 
<dd>The traffic class of this packet, equivalent to the type-of-service field for IPv4.</dd> 
<dt>flow_label</dt> 
<dd>The flow label of this packet.</dd> 
<dt>len</dt> 
<dd>The payload length (including any extension headers) in bytes for this packet.</dd> 
<dt>proto</dt> 
<dd>The IP protocol number for this packet.</dd> 
<dt>hop_limit</dt> 
<dd>The hop limit for this packet, equivalent to the time-to-live field for IPv4.</dd> 
<dt>src_ip</dt> 
<dd>The source IP address for this packet in colon-separated hextet notation.</dd> 
<dt>dest_ip</dt> 
<dd>The destination IP address for this packet in colon-separated hextet notation.</dd> 
<dt>extheaders</dt> 
<dd>Array of any extension headers for this packet, as a hashref containing the fields described below. An ESP (Encapsulating Security Payload) header will not be represented here; as it and any further extension headers and the payload data will be encrypted, it will be instead represented as the packet payload data itself, with a protocol number of 50 (&quot;IPv6_EXTHEADER_ESP&quot;).</dd> 
<dt>data</dt> 
<dd>The encapsulated data (payload) for this IPv6 packet.</dd>
</dl>
<p>Extension headers may contain the following fields.</p>
<dl> 
<dt>type</dt> 
<dd>The extension header type number.</dd> 
<dt>len</dt> 
<dd>The extension header length, in 8-byte units, minus the first 8-byte unit. (For Authentication extension headers, this length is in 4-byte units, minus the first two 4-byte units.)</dd> 
<dt>data</dt> 
<dd>The remaining contents of the extension header following the next-header and length bytes.</dd>
</dl> <h3>Exports</h3>
<dl> 
<dt>default</dt> 
<dd>none</dd> 
<dt>tags</dt> 
<dd>The following tags group together related exportable items.</dd>
</dl> <dl> 
<dt>&quot;:protos&quot;</dt> 
 
<dt>&quot;:tos&quot;</dt> 
 
<dt>&quot;:misc&quot;</dt> 
<dd>Re-exported from NetPacket::IP for convenience.</dd> 
<dt>&quot;:extheaders&quot;</dt> 
<dd>IPv6_EXTHEADER_HOPBYHOP IPv6_EXTHEADER_ROUTING IPv6_EXTHEADER_FRAGMENT IPv6_EXTHEADER_ESP IPv6_EXTHEADER_AUTH IPv6_EXTHEADER_NONEXT IPv6_EXTHEADER_DESTOPT IPv6_EXTHEADER_MOBILITY IPv6_EXTHEADER_HOSTIDENT IPv6_EXTHEADER_SHIM6 IPv6_EXTHEADER_TESTING1 IPv6_EXTHEADER_TESTING2</dd> 
<dt>&quot;:versions&quot;</dt> 
<dd>IP_VERSION_IPv6</dd> 
<dt>&quot;:strip&quot;</dt> 
<dd>Import the strip function &quot;ipv6_strip&quot;.</dd> 
<dt>&quot;:ALL&quot;</dt> 
<dd>All the above exportable items.</dd>
</dl>  <h2>EXAMPLE</h2>
<p>The following script dumps IPv6 frames by IP address and protocol to standard output.</p>

<pre>  #!/usr/bin/perl -w
  use strict;
  use Net::PcapUtils;
  use NetPacket::Ethernet qw(:strip);
  use NetPacket::IPv6;
  sub process_pkt {
      my ($user, $hdr, $pkt) = @_;
      my $ip_obj = NetPacket::IPv6-&gt;decode(eth_strip($pkt));
      print(&quot;$ip_obj-&gt;{src_ip}:$ip_obj-&gt;{dest_ip} $ip_obj-&gt;{proto}\n&quot;);
  }
  Net::PcapUtils::loop(\&amp;process_pkt, FILTER =&gt; 'ip6');
</pre> <h2>TODO</h2>
<dl> 
<dt>More specific keys for well-defined extension headers.</dt> 
 
<dt>Parse routing extension headers to correctly compute upper-level checksums.</dt> 

</dl> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2018 Dan Book.</p>
<p>This module is free software. You can redistribute it and/or modify it under the terms of the Artistic License 2.0.</p>
<p>This program is distributed in the hope that it will be useful, but without any warranty; without even the implied warranty of merchantability or fitness for a particular purpose.</p> <h2>AUTHOR</h2>
<p>Dan Book &lt;dbook@cpan.org&gt;</p>
