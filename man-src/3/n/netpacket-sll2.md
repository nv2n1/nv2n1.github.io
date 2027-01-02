---
title: "NetPacket::SLL2(3)"
name: "netpacket-sll2"
section: "3"
letter: "n"
url: "/docs/linux/man/3-netpacket-sll2/"
description: "NetPacket::SLL2 – Assemble and disassemble Linux cooked capture (SLL2) packets."
---

<p>NetPacket::SLL2 – Assemble and disassemble Linux cooked capture (SLL2) packets.</p> <h2>VERSION</h2>
<p>version 1.8.0</p> <h2>SYNOPSIS</h2>
<pre><code>  use NetPacket::SLL2;
  my $sll_obj = NetPacket::SLL2-&gt;decode($raw_pkt);
  my $sll_pkt = $sll_obj-&gt;encode();
  my $sll_data = NetPacket::SLL2::strip($raw_pkt);</code></pre><h2>DESCRIPTION</h2>
<p>&quot;NetPacket::SLL2&quot; provides a set of routines for assembling and disassembling packets using Linux cooked capture (libpcap SLL2). Linux cooked capture is a pseudo-link-layer used by libpcap when capturing packets on the &quot;any&quot; device (because packets may have different link layer headers) or when the native link layer headers can't be used.</p>
<p>See &lt;https://gitlab.com/wireshark/wireshark/-/wikis/SLL&gt; and &lt;https://www.tcpdump.org/linktypes/LINKTYPE_LINUX_SLL2.html&gt; for more details on the SLL2 protocol.</p> <h3>Methods</h3>
<dl> 
<dt>&quot;NetPacket::SLL2-&gt;decode([RAW PACKET])&quot;</dt> 
<dd>Decode the raw packet data given and return an object containing instance data. This method will quite happily decode garbage input. It is the responsibility of the programmer to ensure valid packet data is passed to this method.</dd> 
<dt>&quot;$sll_obj-&gt;encode()&quot;</dt> 
<dd>Return an SLL2 packet encoded with the instance data specified.</dd>
</dl> <h3>Functions</h3>
<dl> 
<dt>&quot;NetPacket::SLL2::strip([RAW PACKET])&quot;</dt> 
<dd>Return the encapsulated data (or payload) contained in the SLL2 packet. This data is suitable to be used as input for other &quot;NetPacket::*&quot; modules. <p>This function is equivalent to creating an object using the decode() constructor and returning the &quot;data&quot; field of that object.</p> </dd>
</dl> <h3>Instance data</h3>
<p>The instance data for the &quot;NetPacket::SLL2&quot; object consists of the following fields.</p>
<dl> 
<dt>proto</dt> 
<dd>The protocol type for the packet. Usually an ethernet protocol type, but the meaning depends on the device type as described at &lt;https://www.tcpdump.org/linktypes/LINKTYPE_LINUX_SLL2.html&gt;.</dd> 
<dt>interface</dt> 
<dd>The 1-based index of the interface this packet was observed on.</dd> 
<dt>htype</dt> 
<dd>The device type as a Linux ARP hardware type &lt;https://www.iana.org/assignments/arp-parameters/arp-parameters.xhtml&gt;.</dd> 
<dt>type</dt> 
<dd>The SLL packet type.  <pre>  # SLL_TYPE_UNICAST
  0, if the packet was specifically sent to us by somebody else;
  # SLL_TYPE_BROADCAST
  1, if the packet was broadcast by somebody else;
  # SLL_TYPE_MULTICAST
  2, if the packet was multicast, but not broadcast, by somebody else;
  # SLL_TYPE_SENT_TO_OTHER
  3, if the packet was sent to somebody else by somebody else;
  # SLL_TYPE_SENT_BY_US
  4, if the packet was sent by us.
    </pre> </dd> 
<dt>src_addr</dt> 
<dd>Up to the first 8 bytes of the source link-layer address for this packet as a hex string.</dd> 
<dt>data</dt> 
<dd>The encapsulated data (payload) for this SLL2 packet.</dd>
</dl> <h3>Exports</h3>
<dl> 
<dt>default</dt> 
<dd>none</dd> 
<dt>tags</dt> 
<dd>The following tags group together related exportable items.</dd>
</dl> <dl> 
<dt>&quot;:types&quot;</dt> 
<dd>Re-exported from NetPacket::SLL for convenience.</dd> 
<dt>&quot;:strip&quot;</dt> 
<dd>Import the strip function &quot;sll2_strip&quot;.</dd> 
<dt>&quot;:ALL&quot;</dt> 
<dd>All the above exportable items.</dd>
</dl>  <h2>EXAMPLE</h2>
<p>The following script prints the source address, device type, and protocol type of each packet to standard output.</p>

<pre>  #!/usr/bin/perl
  use strict;
  use warnings;
  use Net::PcapUtils;
  use NetPacket::SLL2;
  sub process_pkt {
      my ($user, $hdr, $pkt) = @_;
      my $sll_obj = NetPacket::SLL2-&gt;decode($pkt);
      print(&quot;$sll_obj-&gt;{src_addr} $sll_obj-&gt;{htype} $sll_obj-&gt;{proto}\n&quot;);
  }
  Net::PcapUtils::loop(\&amp;process_pkt);
</pre> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2021 Dan Book.</p>
<p>This module is free software. You can redistribute it and/or modify it under the terms of the Artistic License 2.0.</p>
<p>This program is distributed in the hope that it will be useful, but without any warranty; without even the implied warranty of merchantability or fitness for a particular purpose.</p> <h2>AUTHOR</h2>
<p>Dan Book &lt;dbook@cpan.org&gt;</p>
