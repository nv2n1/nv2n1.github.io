---
title: "NetPacket::ICMP(3)"
name: "netpacket-icmp"
section: "3"
letter: "n"
url: "/docs/linux/man/3-netpacket-icmp/"
description: "NetPacket::ICMP – Assemble and disassemble ICMP (Internet Control Message Protocol) packets."
---

<p>NetPacket::ICMP – Assemble and disassemble ICMP (Internet Control Message Protocol) packets.</p> <h2>VERSION</h2>
<p>version 1.8.0</p> <h2>SYNOPSIS</h2>
<pre><code>  use NetPacket::ICMP;
  $icmp_obj = NetPacket::ICMP-&gt;decode($raw_pkt);
  $icmp_pkt = NetPacket::ICMP-&gt;encode();
  $icmp_data = NetPacket::ICMP::strip($raw_pkt);</code></pre><h2>DESCRIPTION</h2>
<p>&quot;NetPacket::ICMP&quot; provides a set of routines for assembling and disassembling packets using ICMP (Internet Control Message Protocol).</p> <h3>Methods</h3>
<dl> 
<dt>&quot;NetPacket::ICMP-&gt;decode([RAW PACKET])&quot;</dt> 
<dd>Decode the raw packet data given and return an object containing instance data. This method will quite happily decode garbage input. It is the responsibility of the programmer to ensure valid packet data is passed to this method.</dd> 
<dt>&quot;NetPacket::ICMP-&gt;encode()&quot;</dt> 
<dd>Return an ICMP packet encoded with the instance data specified.</dd>
</dl> <h3>Functions</h3>
<dl> 
<dt>&quot;NetPacket::ICMP::strip([RAW PACKET])&quot;</dt> 
<dd>Return the encapsulated data (or payload) contained in the ICMP packet.</dd>
</dl> <h3>Instance data</h3>
<p>The instance data for the &quot;NetPacket::ICMP&quot; object consists of the following fields.</p>
<dl> 
<dt>type</dt> 
<dd>The ICMP message type of this packet.</dd> 
<dt>code</dt> 
<dd>The ICMP message code of this packet.</dd> 
<dt>cksum</dt> 
<dd>The checksum for this packet.</dd> 
<dt>data</dt> 
<dd>The encapsulated data (payload) for this packet.</dd>
</dl> <h3>Exports</h3>
<dl> 
<dt>default</dt> 
<dd>none</dd> 
<dt>exportable</dt> 
<dd>ICMP message types: <br/> ICMP_ECHOREPLY ICMP_UNREACH ICMP_SOURCEQUENCH <br/> ICMP_REDIRECT ICMP_ECHO ICMP_ROUTERADVERT <br/> ICMP_ROUTERSOLICIT ICMP_TIMXCEED ICMP_PARAMPROB <br/> ICMP_TSTAMP ICMP_TSTAMPREPLY ICMP_IREQ ICMP_IREQREPLY <br/> ICMP_MASKREQ ICMP_MASKREPLY</dd> 
<dt>tags</dt> 
<dd>The following tags group together related exportable items.</dd>
</dl> <dl> 
<dt>&quot;:types&quot;</dt> 
<dd> <pre>  ICMP_ECHOREPLY ICMP_UNREACH ICMP_SOURCEQUENCH
  ICMP_REDIRECT ICMP_ECHO ICMP_ROUTERADVERT
  ICMP_ROUTERSOLICIT ICMP_TIMXCEED ICMP_PARAMPROB
  ICMP_TSTAMP ICMP_TSTAMPREPLY ICMP_IREQ
  ICMP_IREQREPLY ICMP_MASKREQ ICMP_MASKREPLY
    </pre> </dd> 
<dt>&quot;:strip&quot;</dt> 
<dd>Import the strip function &quot;icmp_strip&quot;.</dd> 
<dt>&quot;:ALL&quot;</dt> 
<dd>All the above exportable items.</dd>
</dl>  <h2>EXAMPLE</h2>
<p>The following example prints the ICMP type, code, and checksum fields.</p>

<pre>  #!/usr/bin/perl -w
  use strict;
  use Net::PcapUtils;
  use NetPacket::Ethernet qw(:strip);
  use NetPacket::IP qw(:strip);
  use NetPacket::ICMP;
  sub process_pkt {
      my ($user, $hdr, $pkt) = @_;
      my $ip_obj = NetPacket::IP-&gt;decode(eth_strip($pkt));
      my $icmp_obj = NetPacket::ICMP-&gt;decode(ip_strip($ip_obj));
      print(&quot;Type: $icmp_obj-&gt;{type}\n&quot;);
      print(&quot;Code: $icmp_obj-&gt;{code}\n&quot;);
      print(&quot;Checksum: $icmp_obj-&gt;{cksum}\n\n&quot;);
  }
  Net::PcapUtils::loop(\&amp;process_pkt, FILTER =&gt; 'icmp');
</pre> <h2>TODO</h2>
<dl> 
<dt>Create constants</dt> 

</dl> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2001 Tim Potter and Stephanie Wehner.</p>
<p>Copyright (c) 1995,1996,1997,1998,1999 ANU and CSIRO on behalf of the participants in the CRC for Advanced Computational Systems ('ACSys').</p>
<p>This module is free software. You can redistribute it and/or modify it under the terms of the Artistic License 2.0.</p>
<p>This program is distributed in the hope that it will be useful, but without any warranty; without even the implied warranty of merchantability or fitness for a particular purpose.</p> <h2>AUTHOR</h2>
<p>Tim Potter &lt;tpot@samba.org&gt;</p>
<p>Stephanie Wehner &lt;atrak@itsx.com&gt;</p>
