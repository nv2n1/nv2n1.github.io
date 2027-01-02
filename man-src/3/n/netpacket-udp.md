---
title: "NetPacket::UDP(3)"
name: "netpacket-udp"
section: "3"
letter: "n"
url: "/docs/linux/man/3-netpacket-udp/"
description: "NetPacket::UDP – Assemble and disassemble UDP (User Datagram Protocol) packets."
---

<p>NetPacket::UDP – Assemble and disassemble UDP (User Datagram Protocol) packets.</p> <h2>VERSION</h2>
<p>version 1.8.0</p> <h2>SYNOPSIS</h2>
<pre><code>  use NetPacket::UDP;
  $udp_obj = NetPacket::UDP-&gt;decode($raw_pkt);
  $udp_pkt = $udp_obj-&gt;encode($l3_obj);
  $udp_data = NetPacket::UDP::strip($raw_pkt);</code></pre><h2>DESCRIPTION</h2>
<p>&quot;NetPacket::UDP&quot; provides a set of routines for assembling and disassembling packets using UDP (User Datagram Protocol).</p> <h3>Methods</h3>
<dl> 
<dt>&quot;NetPacket::UDP-&gt;decode([RAW PACKET])&quot;</dt> 
<dd>Decode the raw packet data given and return an object containing instance data. This method will quite happily decode garbage input. It is the responsibility of the programmer to ensure valid packet data is passed to this method.</dd> 
<dt>&quot;$udp_packet-&lt;gt&quot;encode($l3_obj)&gt;</dt> 
<dd>Return the encoded version of the UDP packet object. Needs part of the IP header contained (src_ip and dest_ip specifically) in $l3_obj, in order to calculate the UDP checksum. The length field will also be set automatically based on values provided.</dd>
</dl> <h3>Functions</h3>
<dl> 
<dt>&quot;NetPacket::UDP::strip([RAW PACKET])&quot;</dt> 
<dd>Return the encapsulated data (or payload) contained in the UDP packet. This data is suitable to be used as input for other &quot;NetPacket::*&quot; modules. <p>This function is equivalent to creating an object using the decode() constructor and returning the &quot;data&quot; field of that object.</p> </dd>
</dl> <h3>Instance data</h3>
<p>The instance data for the &quot;NetPacket::UDP&quot; object consists of the following fields.</p>
<dl> 
<dt>src_port</dt> 
<dd>The source UDP port for the datagram.</dd> 
<dt>dest_port</dt> 
<dd>The destination UDP port for the datagram.</dd> 
<dt>len</dt> 
<dd>The length (including length of header) in bytes for this packet.</dd> 
<dt>cksum</dt> 
<dd>The checksum value for this packet.</dd> 
<dt>data</dt> 
<dd>The encapsulated data (payload) for this packet.</dd>
</dl> <h3>IP data</h3>
<p>The IP data for the $l3_obj object consists of the following fields. Additional items may be supplied as well as passing the whole object returned by NetPacket::IP-&gt;decode but are unnecessary.</p>
<dl> 
<dt>src_ip</dt> 
<dd>The source IP for the datagram</dd> 
<dt>dest_ip</dt> 
<dd>The destination IP for the datagram</dd>
</dl> <h3>Exports</h3>
<dl> 
<dt>default</dt> 
<dd>none</dd> 
<dt>exportable</dt> 
<dd>udp_strip</dd> 
<dt>tags</dt> 
<dd>The following tags group together related exportable items.</dd>
</dl> <dl> 
<dt>&quot;:strip&quot;</dt> 
<dd>Import the strip function &quot;udp_strip&quot;.</dd> 
<dt>&quot;:ALL&quot;</dt> 
<dd>All the above exportable items.</dd>
</dl>  <h2>EXAMPLE</h2>
<p>The following example prints the source IP address and port, the destination IP address and port, and the UDP packet length:</p>

<pre>  #!/usr/bin/perl -w
  use strict;
  use Net::PcapUtils;
  use NetPacket::Ethernet qw(:strip);
  use NetPacket::IP;
  use NetPacket::UDP;
  sub process_pkt {
      my($arg, $hdr, $pkt) = @_;
      my $ip_obj = NetPacket::IP-&gt;decode(eth_strip($pkt));
      my $udp_obj = NetPacket::UDP-&gt;decode($ip_obj-&gt;{data});
      print(&quot;$ip_obj-&gt;{src_ip}:$udp_obj-&gt;{src_port} -&gt; &quot;,
            &quot;$ip_obj-&gt;{dest_ip}:$udp_obj-&gt;{dest_port} &quot;,
            &quot;$udp_obj-&gt;{len}\n&quot;);
  }
  Net::PcapUtils::loop(\&amp;process_pkt, FILTER =&gt; 'udp');
</pre>
<p>The following is an example use in combination with Net::Divert to alter the payload of packets that pass through. All occurrences of foo will be replaced with bar. This example is easy to test with netcat, but otherwise makes little sense. :) Adapt to your needs:</p>

<pre>    use Net::Divert;
    use NetPacket::IP qw(IP_PROTO_UDP);
    use NetPacket::UDP;
    $divobj = Net::Divert-&gt;new('yourhost',9999);
    $divobj-&gt;getPackets(\&amp;alterPacket);
    sub alterPacket
    {
        my ($data, $fwtag) = @_;
        $ip_obj = NetPacket::IP-&gt;decode($data);
        if($ip_obj-&gt;{proto} == IP_PROTO_UDP) {
            # decode the UDP header
            $udp_obj = NetPacket::UDP-&gt;decode($ip_obj-&gt;{data});
            # replace foo in the payload with bar
            $udp_obj-&gt;{data} =~ s/foo/bar/g;
            # re-encode the packet
            $ip_obj-&gt;{data} = $udp_obj-&gt;encode($udp_obj, $ip_obj);
            $data = $ip_obj-&gt;encode;
        }
        $divobj-&gt;putPacket($data,$fwtag);
    }
</pre> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2001 Tim Potter.</p>
<p>Copyright (c) 1995,1996,1997,1998,1999 ANU and CSIRO on behalf of the participants in the CRC for Advanced Computational Systems ('ACSys').</p>
<p>This module is free software. You can redistribute it and/or modify it under the terms of the Artistic License 2.0.</p>
<p>This program is distributed in the hope that it will be useful, but without any warranty; without even the implied warranty of merchantability or fitness for a particular purpose.</p> <h2>AUTHOR</h2>
<p>Tim Potter &lt;tpot@samba.org&gt;</p>
<p>Stephanie Wehner &lt;atrak@itsx.com&gt;</p>
<p>Yanick Champoux &lt;yanick@cpan.org&gt;</p>
