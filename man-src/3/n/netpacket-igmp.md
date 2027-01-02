---
title: "NetPacket::IGMP(3)"
name: "netpacket-igmp"
section: "3"
letter: "n"
url: "/docs/linux/man/3-netpacket-igmp/"
description: "NetPacket::IGMP – Assemble and disassemble IGMP (Internet Group Management Protocol) packets."
---

<p>NetPacket::IGMP – Assemble and disassemble IGMP (Internet Group Management Protocol) packets.</p> <h2>VERSION</h2>
<p>version 1.8.0</p> <h2>SYNOPSIS</h2>
<pre><code>  use NetPacket::IGMP;
  $igmp_obj = NetPacket::IGMP-&gt;decode($raw_pkt);
  $igmp_pkt = NetPacket::IGMP-&gt;encode(params...);   # Not implemented
  $igmp_data = NetPacket::IGMP::strip($raw_pkt);</code></pre><h2>DESCRIPTION</h2>
<p>&quot;NetPacket::IGMP&quot; provides a set of routines for assembling and disassembling packets using IGMP (Internet Group Management Protocol).</p> <h3>Methods</h3>
<dl> 
<dt>&quot;NetPacket::IGMP-&gt;decode([RAW PACKET])&quot;</dt> 
<dd>Decode the raw packet data given and return an object containing instance data. This method will quite happily decode garbage input. It is the responsibility of the programmer to ensure valid packet data is passed to this method.</dd> 
<dt>&quot;NetPacket::IGMP-&gt;encode(param =&gt; value)&quot;</dt> 
<dd>Return an IGMP packet encoded with the instance data specified. Not implemented.</dd>
</dl> <h3>Functions</h3>
<dl> 
<dt>&quot;NetPacket::IGMP::strip([RAW PACKET])&quot;</dt> 
<dd>Return the encapsulated data (or payload) contained in the IGMP packet. This function returns undef as there is no encapsulated data in an IGMP packet.</dd>
</dl> <h3>Instance data</h3>
<p>The instance data for the &quot;NetPacket::IGMP&quot; object consists of the following fields.</p>
<dl> 
<dt>version</dt> 
<dd>The IGMP version of this packet.</dd> 
<dt>type</dt> 
<dd>The message type for this packet.</dd> 
<dt>len</dt> 
<dd>The length (including length of header) in bytes for this packet.</dd> 
<dt>subtype</dt> 
<dd>The message subtype for this packet.</dd> 
<dt>cksum</dt> 
<dd>The checksum for this packet.</dd> 
<dt>group_addr</dt> 
<dd>The group address specified in this packet.</dd> 
<dt>data</dt> 
<dd>The encapsulated data (payload) for this packet.</dd>
</dl> <h3>Exports</h3>
<dl> 
<dt>default</dt> 
<dd>none</dd> 
<dt>exportable</dt> 
<dd>IGMP_VERSION_RFC998 IGMP_VERSION_RFC1112 IGMP_HOST_MQUERY IGMP_HOST_MREPORT IGMP_IP_NO_HOSTS IGMP_IP_ALL_HOSTS IGMP_IP_ALL_ROUTERS</dd> 
<dt>tags</dt> 
<dd>The following tags group together related exportable items.</dd>
</dl> <dl> 
<dt>&quot;:strip&quot;</dt> 
<dd>Import the strip function &quot;igmp_strip&quot;.</dd> 
<dt>&quot;:versions&quot;</dt> 
<dd>IGMP_VERSION_RFC998 IGMP_VERSION_RFC1112</dd> 
<dt>&quot;:msgtypes&quot;</dt> 
<dd>IGMP_HOST_MQUERY IGMP_HOST_MREPORT</dd> 
<dt>&quot;:group_addrs&quot;</dt> 
<dd>IGMP_IP_NO_HOSTS IGMP_IP_ALL_HOSTS IGMP_IP_ALL_ROUTERS</dd> 
<dt>&quot;:ALL&quot;</dt> 
<dd>All the above exportable items.</dd>
</dl>  <h2>EXAMPLE</h2>
<p>The following script dumps UDP frames by IP address and UDP port to standard output.</p>

<pre>  #!/usr/bin/perl -w
  use strict;
  use Net::PcapUtils;
  use NetPacket::Ethernet qw(:strip);
  use NetPacket::IP;
  use NetPacket::IGMP;
  sub process_pkt {
      my($arg, $hdr, $pkt) = @_;
      my $ip_obj = NetPacket::IP-&gt;decode(eth_strip($pkt));
      my $igmp_obj = NetPacket::IGMP-&gt;decode($ip_obj-&gt;{data});
      print(&quot;$ip_obj-&gt;{src_ip} -&gt; $ip_obj-&gt;{dest_ip} &quot;,
            &quot;$igmp_obj-&gt;{type}/$igmp_obj-&gt;{subtype} &quot;,
            &quot;$igmp_obj-&gt;{group_addr}\n&quot;);
  }
  Net::PcapUtils::loop(\&amp;process_pkt, FILTER =&gt; 'igmp');
</pre> <h2>TODO</h2>
<dl> 
<dt>Implement <b>encode()</b> function</dt> 

</dl> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2001 Tim Potter.</p>
<p>Copyright (c) 1995,1996,1997,1998,1999 ANU and CSIRO on behalf of the participants in the CRC for Advanced Computational Systems ('ACSys').</p>
<p>This module is free software. You can redistribute it and/or modify it under the terms of the Artistic License 2.0.</p>
<p>This program is distributed in the hope that it will be useful, but without any warranty; without even the implied warranty of merchantability or fitness for a particular purpose.</p> <h2>AUTHOR</h2>
<p>Tim Potter &lt;tpot@samba.org&gt;</p>
