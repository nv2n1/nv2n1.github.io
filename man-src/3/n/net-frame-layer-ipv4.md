---
title: "Net::Frame::Layer::IPv4(3)"
name: "net-frame-layer-ipv4"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-frame-layer-ipv4/"
description: "Net::Frame::Layer::IPv4 – Internet Protocol v4 layer object"
---

<p>Net::Frame::Layer::IPv4 – Internet Protocol v4 layer object</p> <h2>SYNOPSIS</h2>
<pre><code>   use Net::Frame::Layer::IPv4 qw(:consts);
   # Build a layer
   my $layer = Net::Frame::Layer::IPv4-&gt;new(
      version  =&gt; 4,
      tos      =&gt; 0,
      id       =&gt; getRandom16bitsInt(),
      length   =&gt; NF_IPv4_HDR_LEN,
      hlen     =&gt; 5,
      flags    =&gt; 0,
      offset   =&gt; 0,
      ttl      =&gt; 128,
      protocol =&gt; NF_IPv4_PROTOCOL_TCP,
      checksum =&gt; 0,
      src      =&gt; '127.0.0.1',
      dst      =&gt; '127.0.0.1',
      options  =&gt; '',
      noFixLen =&gt; 0,
   );
   $layer-&gt;pack;
   print 'RAW: '.$layer-&gt;dump."\n";
   # Read a raw layer
   my $layer = Net::Frame::Layer::IPv4-&gt;new(raw =&gt; $raw);
   print $layer-&gt;print."\n";
   print 'PAYLOAD: '.unpack('H*', $layer-&gt;payload)."\n"
      if $layer-&gt;payload;</code></pre><h2>DESCRIPTION</h2>
<p>This modules implements the encoding and decoding of the IPv4 layer.</p>
<p>RFC: ftp://ftp.rfc-editor.org/in-notes/rfc791.txt</p>
<p>See also <b>Net::Frame::Layer</b> for other attributes and methods.</p> <h2>ATTRIBUTES</h2>
<dl> 
<dt><b>id</b></dt> 
<dd>IP ID of the datagram.</dd> 
<dt><b>ttl</b></dt> 
<dd>Time to live.</dd> 
<dt><b>src</b></dt> 
 
<dt><b>dst</b></dt> 
<dd>Source and destination IP addresses.</dd> 
<dt><b>protocol</b></dt> 
<dd>Of which type the layer 4 is.</dd> 
<dt><b>checksum</b></dt> 
<dd>IP checksum.</dd> 
<dt><b>flags</b></dt> 
<dd>IP Flags.</dd> 
<dt><b>offset</b></dt> 
<dd>IP fragment offset.</dd> 
<dt><b>version</b></dt> 
<dd>IP version, here it is 4.</dd> 
<dt><b>tos</b></dt> 
<dd>Type of service flag.</dd> 
<dt><b>length</b></dt> 
<dd>Total length in bytes of the packet, including IP headers (that is, layer 3 + layer 4 + layer 7).</dd> 
<dt><b>hlen</b></dt> 
<dd>Header length in number of words, including IP options.</dd> 
<dt><b>options</b></dt> 
<dd>IP options, as a hexadecimal string.</dd> 
<dt><b>noFixLen</b></dt> 
<dd>Since the byte ordering of <b>length</b> attribute varies from system to system, a subroutine inside this module detects which byte order to use. Sometimes, like when you build <b>Net::Frame::Layer::8021Q</b> layers, you may have the need to avoid this. So set it to 1 in order to avoid fixing. Default is 0 (that is to fix).</dd>
</dl>
<p>The following are inherited attributes. See <b>Net::Frame::Layer</b> for more information.</p>
<dl> 
<dt><b>raw</b></dt> 
 
<dt><b>payload</b></dt> 
 
<dt><b>nextLayer</b></dt> 

</dl> <h2>METHODS</h2>
<dl> 
<dt><b>new</b></dt> 
 
<dt><b>new</b> (hash)</dt> 
<dd>Object constructor. You can pass attributes that will overwrite default ones. See <b>SYNOPSIS</b> for default values.</dd> 
<dt><b>getHeaderLength</b></dt> 
<dd>Returns the header length in bytes, not including IP options.</dd> 
<dt><b>getOptionsLength</b></dt> 
<dd>Returns the length in bytes of IP options. 0 if none.</dd> 
<dt><b>computeLengths</b> ({ payloadLength =&gt; VALUE })</dt> 
<dd>In order to compute lengths attributes within IPv4 header, you need to pass via a hashref the number of bytes contained in IPv4 payload (that is, the sum of all layers after the IPv4 one).</dd> 
<dt><b>computeChecksums</b></dt> 
<dd>Computes the IPv4 checksum.</dd>
</dl>
<p>The following are inherited methods. Some of them may be overridden in this layer, and some others may not be meaningful in this layer. See <b>Net::Frame::Layer</b> for more information.</p>
<dl> 
<dt><b>layer</b></dt> 
 
<dt><b>computeLengths</b></dt> 
 
<dt><b>computeChecksums</b></dt> 
 
<dt><b>pack</b></dt> 
 
<dt><b>unpack</b></dt> 
 
<dt><b>encapsulate</b></dt> 
 
<dt><b>getLength</b></dt> 
 
<dt><b>getPayloadLength</b></dt> 
 
<dt><b>print</b></dt> 
 
<dt><b>dump</b></dt> 

</dl> <h2>CONSTANTS</h2>
<p>Load them: use Net::Frame::Layer::IPv4 qw(:consts);</p>
<dl> 
<dt><b>NF_IPv4_PROTOCOL_ICMPv4</b></dt> 
 
<dt><b>NF_IPv4_PROTOCOL_IGMP</b></dt> 
 
<dt><b>NF_IPv4_PROTOCOL_IPIP</b></dt> 
 
<dt><b>NF_IPv4_PROTOCOL_TCP</b></dt> 
 
<dt><b>NF_IPv4_PROTOCOL_EGP</b></dt> 
 
<dt><b>NF_IPv4_PROTOCOL_IGRP</b></dt> 
 
<dt><b>NF_IPv4_PROTOCOL_CHAOS</b></dt> 
 
<dt><b>NF_IPv4_PROTOCOL_UDP</b></dt> 
 
<dt><b>NF_IPv4_PROTOCOL_IDP</b></dt> 
 
<dt><b>NF_IPv4_PROTOCOL_DCCP</b></dt> 
 
<dt><b>NF_IPv4_PROTOCOL_IPv6</b></dt> 
 
<dt><b>NF_IPv4_PROTOCOL_IPv6ROUTING</b></dt> 
 
<dt><b>NF_IPv4_PROTOCOL_IPv6FRAGMENT</b></dt> 
 
<dt><b>NF_IPv4_PROTOCOL_IDRP</b></dt> 
 
<dt><b>NF_IPv4_PROTOCOL_RSVP</b></dt> 
 
<dt><b>NF_IPv4_PROTOCOL_GRE</b></dt> 
 
<dt><b>NF_IPv4_PROTOCOL_ESP</b></dt> 
 
<dt><b>NF_IPv4_PROTOCOL_AH</b></dt> 
 
<dt><b>NF_IPv4_PROTOCOL_ICMPv6</b></dt> 
 
<dt><b>NF_IPv4_PROTOCOL_EIGRP</b></dt> 
 
<dt><b>NF_IPv4_PROTOCOL_OSPF</b></dt> 
 
<dt><b>NF_IPv4_PROTOCOL_ETHERIP</b></dt> 
 
<dt><b>NF_IPv4_PROTOCOL_PIM</b></dt> 
 
<dt><b>NF_IPv4_PROTOCOL_VRRP</b></dt> 
 
<dt><b>NF_IPv4_PROTOCOL_STP</b></dt> 
 
<dt><b>NF_IPv4_PROTOCOL_SCTP</b></dt> 
 
<dt><b>NF_IPv4_PROTOCOL_UDPLITE</b></dt> 
<dd>Various protocol type constants.</dd> 
<dt><b>NF_IPv4_MORE_FRAGMENT</b></dt> 
 
<dt><b>NF_IPv4_DONT_FRAGMENT</b></dt> 
 
<dt><b>NF_IPv4_RESERVED_FRAGMENT</b></dt> 
<dd>Various possible flags.</dd>
</dl> <h2>SEE ALSO</h2>
<p>Net::Frame::Layer</p> <h2>AUTHOR</h2>
<p>Patrice &lt;GomoR&gt; Auffret</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (c) 2006-2019, Patrice &lt;GomoR&gt; Auffret</p>
<p>You may distribute this module under the terms of the Artistic license. See LICENSE.Artistic file in the source distribution archive.</p>
