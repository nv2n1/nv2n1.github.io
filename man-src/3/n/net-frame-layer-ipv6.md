---
title: "Net::Frame::Layer::IPv6(3)"
name: "net-frame-layer-ipv6"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-frame-layer-ipv6/"
description: "Net::Frame::Layer::IPv6 – Internet Protocol v6 layer object"
---

<p>Net::Frame::Layer::IPv6 – Internet Protocol v6 layer object</p> <h2>SYNOPSIS</h2>
<pre><code>   use Net::Frame::Layer::IPv6 qw(:consts);
   # Build a layer
   my $layer = Net::Frame::Layer::IPv6-&gt;new(
      version       =&gt; 6,
      trafficClass  =&gt; 0,
      flowLabel     =&gt; 0,
      nextHeader    =&gt; NF_IPv6_PROTOCOL_TCP,
      hopLimit      =&gt; 0xff,
      src           =&gt; '::1',
      dst           =&gt; '::1',
      payloadLength =&gt; 0,
   );
   $layer-&gt;pack;
   print 'RAW: '.$layer-&gt;dump."\n";
   # Read a raw layer
   my $layer = Net::Frame::Layer::IPv6-&gt;new(raw = $raw);
   print $layer-&gt;print."\n";
   print 'PAYLOAD: '.unpack('H*', $layer-&gt;payload)."\n"
      if $layer-&gt;payload;</code></pre><h2>DESCRIPTION</h2>
<p>This modules implements the encoding and decoding of the IPv6 layer.</p>
<p>RFC: ftp://ftp.rfc-editor.org/in-notes/rfc2460.txt</p>
<p>See also <b>Net::Frame::Layer</b> for other attributes and methods.</p> <h2>ATTRIBUTES</h2>
<dl> 
<dt><b>version</b> - 4 bits</dt> 
<dd>Version of Internet Protocol header.</dd> 
<dt><b>trafficClass</b> - 8 bits</dt> 
<dd>Traffic class field. Was Type of Service in IPv4.</dd> 
<dt><b>flowLabel</b> - 20 bits</dt> 
<dd>Flow label class field. Was IP ID in IPv4.</dd> 
<dt><b>nextHeader</b> - 8 bits</dt> 
<dd>The type of next header. Was protocol in IPv4.</dd> 
<dt><b>protocol</b></dt> 
<dd>Is an alias for <b>nextHeader</b>.</dd> 
<dt><b>payloadLength</b> - 16 bits</dt> 
<dd>Length in bytes of encapsulated layers (usually, that is layer 4 + layer 7).</dd> 
<dt><b>hopLimit</b> - 8 bits</dt> 
<dd>Was TTL field in IPv4.</dd> 
<dt><b>src</b> - 32 bits</dt> 
 
<dt><b>dst</b> - 32 bits</dt> 
<dd>Source and destination addresses.</dd>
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
<dt><b>computeLengths</b> ({ payloadLength =&gt; VALUE })</dt> 
<dd>In order to compute lengths attributes within IPv6 header, you need to pass via a hashref the number of bytes contained in IPv6 payload (that is, the sum of all layers after the IPv6 one).</dd>
</dl>
<p>The following are inherited methods. Some of them may be overridden in this layer, and some others may not be meaningful in this layer. See <b>Net::Frame::Layer</b> for more information.</p>
<dl> 
<dt><b>layer</b></dt> 
 
<dt><b>computeLengths</b></dt> 
 
<dt><b>pack</b></dt> 
 
<dt><b>unpack</b></dt> 
 
<dt><b>encapsulate</b></dt> 
 
<dt><b>getLength</b></dt> 
 
<dt><b>print</b></dt> 
 
<dt><b>dump</b></dt> 

</dl> <h2>CONSTANTS</h2>
<p>Load them: use Net::Frame::Layer::IPv6 qw(:consts);</p>
<dl> 
<dt><b>NF_IPv6_PROTOCOL_ICMPv4</b></dt> 
 
<dt><b>NF_IPv6_PROTOCOL_IGMP</b></dt> 
 
<dt><b>NF_IPv6_PROTOCOL_IPIP</b></dt> 
 
<dt><b>NF_IPv6_PROTOCOL_TCP</b></dt> 
 
<dt><b>NF_IPv6_PROTOCOL_EGP</b></dt> 
 
<dt><b>NF_IPv6_PROTOCOL_IGRP</b></dt> 
 
<dt><b>NF_IPv6_PROTOCOL_CHAOS</b></dt> 
 
<dt><b>NF_IPv6_PROTOCOL_UDP</b></dt> 
 
<dt><b>NF_IPv6_PROTOCOL_IDP</b></dt> 
 
<dt><b>NF_IPv6_PROTOCOL_DCCP</b></dt> 
 
<dt><b>NF_IPv6_PROTOCOL_IPv6</b></dt> 
 
<dt><b>NF_IPv6_PROTOCOL_IPv6ROUTING</b></dt> 
 
<dt><b>NF_IPv6_PROTOCOL_IPv6FRAGMENT</b></dt> 
 
<dt><b>NF_IPv6_PROTOCOL_IDRP</b></dt> 
 
<dt><b>NF_IPv6_PROTOCOL_RSVP</b></dt> 
 
<dt><b>NF_IPv6_PROTOCOL_GRE</b></dt> 
 
<dt><b>NF_IPv6_PROTOCOL_ESP</b></dt> 
 
<dt><b>NF_IPv6_PROTOCOL_AH</b></dt> 
 
<dt><b>NF_IPv6_PROTOCOL_ICMPv6</b></dt> 
 
<dt><b>NF_IPv6_PROTOCOL_EIGRP</b></dt> 
 
<dt><b>NF_IPv6_PROTOCOL_OSPF</b></dt> 
 
<dt><b>NF_IPv6_PROTOCOL_ETHERIP</b></dt> 
 
<dt><b>NF_IPv6_PROTOCOL_PIM</b></dt> 
 
<dt><b>NF_IPv6_PROTOCOL_VRRP</b></dt> 
 
<dt><b>NF_IPv6_PROTOCOL_STP</b></dt> 
 
<dt><b>NF_IPv6_PROTOCOL_SCTP</b></dt> 
 
<dt><b>NF_IPv6_PROTOCOL_UDPLITE</b></dt> 
 
<dt><b>NF_IPv6_PROTOCOL_IPv6HOPBYHOP</b></dt> 
 
<dt><b>NF_IPv6_PROTOCOL_GGP</b></dt> 
 
<dt><b>NF_IPv6_PROTOCOL_ST</b></dt> 
 
<dt><b>NF_IPv6_PROTOCOL_CBT</b></dt> 
 
<dt><b>NF_IPv6_PROTOCOL_PUP</b></dt> 
 
<dt><b>NF_IPv6_PROTOCOL_ARGUS</b></dt> 
 
<dt><b>NF_IPv6_PROTOCOL_EMCON</b></dt> 
 
<dt><b>NF_IPv6_PROTOCOL_XNET</b></dt> 
 
<dt><b>NF_IPv6_PROTOCOL_MUX</b></dt> 
 
<dt><b>NF_IPv6_PROTOCOL_DCNMEAS</b></dt> 
 
<dt><b>NF_IPv6_PROTOCOL_HMP</b></dt> 
 
<dt><b>NF_IPv6_PROTOCOL_PRM</b></dt> 
 
<dt><b>NF_IPv6_PROTOCOL_TRUNK1</b></dt> 
 
<dt><b>NF_IPv6_PROTOCOL_TRUNK2</b></dt> 
 
<dt><b>NF_IPv6_PROTOCOL_LEAF1</b></dt> 
 
<dt><b>NF_IPv6_PROTOCOL_LEAF2</b></dt> 
 
<dt><b>NF_IPv6_PROTOCOL_3PC</b></dt> 
 
<dt><b>NF_IPv6_PROTOCOL_IDPR</b></dt> 
 
<dt><b>NF_IPv6_PROTOCOL_XTP</b></dt> 
 
<dt><b>NF_IPv6_PROTOCOL_DDP</b></dt> 
 
<dt><b>NF_IPv6_PROTOCOL_IDPRCMTP</b></dt> 
 
<dt><b>NF_IPv6_PROTOCOL_TPPLUSPLUS</b></dt> 
 
<dt><b>NF_IPv6_PROTOCOL_IL</b></dt> 
 
<dt><b>NF_IPv6_PROTOCOL_SDRP</b></dt> 
 
<dt><b>NF_IPv6_PROTOCOL_IPv6NONEXT</b></dt> 
 
<dt><b>NF_IPv6_PROTOCOL_IPv6DESTINATION</b></dt> 
 
<dt><b>NF_IPv6_PROTOCOL_IPv6MOBILITY</b></dt> 
<dd>Constants for <b>nextHeader</b> attribute.</dd>
</dl> <h2>SEE ALSO</h2>
<p>Net::Frame::Layer</p> <h2>AUTHOR</h2>
<p>Patrice &lt;GomoR&gt; Auffret</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (c) 2006-2017, Patrice &lt;GomoR&gt; Auffret</p>
<p>You may distribute this module under the terms of the Artistic license. See LICENSE.Artistic file in the source distribution archive.</p>
