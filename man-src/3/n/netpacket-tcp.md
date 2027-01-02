---
title: "NetPacket::TCP(3)"
name: "netpacket-tcp"
section: "3"
letter: "n"
url: "/docs/linux/man/3-netpacket-tcp/"
description: "NetPacket::TCP – Assemble and disassemble TCP (Transmission Control Protocol) packets."
---

<p>NetPacket::TCP – Assemble and disassemble TCP (Transmission Control Protocol) packets.</p> <h2>VERSION</h2>
<p>version 1.8.0</p> <h2>SYNOPSIS</h2>
<pre><code>  use NetPacket::TCP;
  $tcp_obj = NetPacket::TCP-&gt;decode($raw_pkt);
  $tcp_pkt = $tcp_obj-&gt;encode($ip_pkt);
  $tcp_data = NetPacket::TCP::strip($raw_pkt);</code></pre><h2>DESCRIPTION</h2>
<p>&quot;NetPacket::TCP&quot; provides a set of routines for assembling and disassembling packets using TCP (Transmission Control Protocol).</p> <h3>Methods</h3>
<dl> 
<dt>&quot;NetPacket::TCP-&gt;decode([RAW PACKET])&quot;</dt> 
<dd>Decode the raw packet data given and return an object containing instance data. This method will quite happily decode garbage input. It is the responsibility of the programmer to ensure valid packet data is passed to this method.</dd> 
<dt>&quot;NetPacket::TCP-&gt;encode($ip_obj)&quot;</dt> 
<dd>Return a TCP packet encoded with the instance data specified. Needs parts of the ip header contained in $ip_obj in order to calculate the TCP checksum.</dd> 
<dt>&quot;$packet-&gt;parse_tcp_options&quot;</dt> 
<dd>Returns a hash (or a hash ref in scalar context) containing the packet's options. <p>For now the method only recognizes well-known and widely used options (MSS, noop, windows scale factor, SACK permitted, SACK, timestamp). If the packet contains options unknown to the method, it may fail.</p> </dd>
</dl> <h3>Functions</h3>
<dl> 
<dt>&quot;NetPacket::TCP::strip([RAW PACKET])&quot;</dt> 
<dd>Return the encapsulated data (or payload) contained in the TCP packet. This data is suitable to be used as input for other &quot;NetPacket::*&quot; modules. <p>This function is equivalent to creating an object using the decode() constructor and returning the &quot;data&quot; field of that object.</p> </dd>
</dl> <h3>Instance data</h3>
<p>The instance data for the &quot;NetPacket::TCP&quot; object consists of the following fields.</p>
<dl> 
<dt>src_port</dt> 
<dd>The source TCP port for the packet.</dd> 
<dt>dest_port</dt> 
<dd>The destination TCP port for the packet.</dd> 
<dt>seqnum</dt> 
<dd>The TCP sequence number for this packet.</dd> 
<dt>acknum</dt> 
<dd>The TCP acknowledgement number for this packet.</dd> 
<dt>hlen</dt> 
<dd>The header length for this packet.</dd> 
<dt>reserved</dt> 
<dd>The 6-bit &quot;reserved&quot; space in the TCP header.</dd> 
<dt>flags</dt> 
<dd>Contains the urg, ack, psh, rst, syn, fin, ece and cwr flags for this packet.</dd> 
<dt>winsize</dt> 
<dd>The TCP window size for this packet.</dd> 
<dt>cksum</dt> 
<dd>The TCP checksum.</dd> 
<dt>urg</dt> 
<dd>The TCP urgent pointer.</dd> 
<dt>options</dt> 
<dd>Any TCP options for this packet in binary form.</dd> 
<dt>data</dt> 
<dd>The encapsulated data (payload) for this packet.</dd>
</dl> <h3>Exports</h3>
<dl> 
<dt>default</dt> 
<dd>FIN SYN RST PSH ACK URG ECE CWR Can be used to set the appropriate flag.</dd> 
<dt>exportable</dt> 
<dd>tcp_strip</dd> 
<dt>tags</dt> 
<dd>The following tags group together related exportable items.</dd>
</dl> <dl> 
<dt>&quot;:strip&quot;</dt> 
<dd>Import the strip function &quot;tcp_strip&quot;.</dd> 
<dt>&quot;:ALL&quot;</dt> 
<dd>All the above exportable items.</dd>
</dl>  <h2>EXAMPLE</h2>
<p>The following script is a primitive pop3 sniffer.</p>

<pre>  #!/usr/bin/perl -w
  use strict;
  use Net::PcapUtils;
  use NetPacket::Ethernet qw(:strip);
  use NetPacket::IP qw(:strip);
  use NetPacket::TCP;
  sub process_pkt {
      my($arg, $hdr, $pkt) = @_;
      my $tcp_obj = NetPacket::TCP-&gt;decode(ip_strip(eth_strip($pkt)));
      if (($tcp_obj-&gt;{src_port} == 110) or ($tcp_obj-&gt;{dest_port} == 110)) {
          print($tcp_obj-&gt;{data});
      }
  }
  Net::PcapUtils::loop(\&amp;process_pkt, FILTER =&gt; 'tcp');
</pre>
<p>The following uses NetPacket together with Net::Divert to add a syn flag to all TCP packets passing through:</p>

<pre>  #!/usr/bin/perl
  use Net::Divert;
  use NetPacket::IP qw(IP_PROTO_TCP);
  use NetPacket::TCP;
  $divobj = Net::Divert-&gt;new('yourhostname',9999);
  $divobj-&gt;getPackets(\&amp;alterPacket);
  sub alterPacket {
      my($packet,$fwtag) = @_;
      # decode the IP header
      $ip_obj = NetPacket::IP-&gt;decode($packet);
      # check if this is a TCP packet
      if($ip_obj-&gt;{proto} == IP_PROTO_TCP) {
          # decode the TCP header
          $tcp_obj = NetPacket::TCP-&gt;decode($ip_obj-&gt;{data});
          # set the syn flag
          $tcp_obj-&gt;{flags} |= SYN;
          # construct the new ip packet
          $ip_obj-&gt;{data} = $tcp_obj-&gt;encode($ip_obj);
          $packet = $ip_obj-&gt;encode;
      }
      # write it back out
      $divobj-&gt;putPacket($packet,$fwtag);
   }
</pre> <h2>TODO</h2>
<dl> 
<dt>Assembly of TCP fragments into a data stream</dt> 
 
<dt>Option processing</dt> 
 
<dt>Nicer processing of TCP flags</dt> 

</dl> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2001 Tim Potter and Stephanie Wehner.</p>
<p>Copyright (c) 1995,1996,1997,1998,1999 ANU and CSIRO on behalf of the participants in the CRC for Advanced Computational Systems ('ACSys').</p>
<p>This module is free software. You can redistribute it and/or modify it under the terms of the Artistic License 2.0.</p>
<p>This program is distributed in the hope that it will be useful, but without any warranty; without even the implied warranty of merchantability or fitness for a particular purpose.</p> <h2>AUTHOR</h2>
<p>Tim Potter &lt;tpot@samba.org&gt;</p>
<p>Stephanie Wehner &lt;atrak@itsx.com&gt;</p>
