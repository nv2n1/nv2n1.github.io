---
title: "Net::Frame::Layer::SLL(3)"
name: "net-frame-layer-sll"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-frame-layer-sll/"
description: "Net::Frame::Layer::SLL – Linux cooked capture layer object"
---

<p>Net::Frame::Layer::SLL – Linux cooked capture layer object</p> <h2>SYNOPSIS</h2>
<pre><code>   use Net::Frame::Layer::SLL qw(:consts);
   # Build a layer
   my $layer = Net::Frame::Layer::SLL-&gt;new(
      packetType    =&gt; NF_SLL_PACKET_TYPE_SENT_BY_US,
      addressType   =&gt; NF_SLL_ADDRESS_TYPE_512,
      addressLength =&gt; 0,
      source        =&gt; 0,
      protocol      =&gt; NF_SLL_PROTOCOL_IPv4,
   );
   $layer-&gt;pack;
   print 'RAW: '.$layer-&gt;dump."\n";
   # Read a raw layer
   my $layer = Net::Frame::Layer::SLL-&gt;new(raw =&gt; $raw);
   print $layer-&gt;print."\n";
   print 'PAYLOAD: '.unpack('H*', $layer-&gt;payload)."\n"
      if $layer-&gt;payload;</code></pre><h2>DESCRIPTION</h2>
<p>This modules implements the encoding and decoding of the Linux cooked capture layer.</p>
<p>See also <b>Net::Frame::Layer</b> for other attributes and methods.</p> <h2>ATTRIBUTES</h2>
<dl> 
<dt><b>packetType</b></dt> 
<dd>Stores the packet type (unicast to us, sent by us ...).</dd> 
<dt><b>addressType</b></dt> 
<dd>The address type.</dd> 
<dt><b>addressLength</b></dt> 
<dd>The length of the previously specified address.</dd> 
<dt><b>source</b></dt> 
<dd>Source address.</dd> 
<dt><b>protocol</b></dt> 
<dd>Encapsulated protocol.</dd>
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
<p>Load them: use Net::Frame::Layer::SLL qw(:consts);</p>
<dl> 
<dt><b>NF_SLL_PACKET_TYPE_SENT_BY_US</b></dt> 
 
<dt><b>NF_SLL_PACKET_TYPE_UNICAST_TO_US</b></dt> 
<dd>Various possible packet types.</dd> 
<dt><b>NF_SLL_PROTOCOL_IPv4</b></dt> 
 
<dt><b>NF_SLL_PROTOCOL_X25</b></dt> 
 
<dt><b>NF_SLL_PROTOCOL_ARP</b></dt> 
 
<dt><b>NF_SLL_PROTOCOL_CGMP</b></dt> 
 
<dt><b>NF_SLL_PROTOCOL_80211</b></dt> 
 
<dt><b>NF_SLL_PROTOCOL_PPPIPCP</b></dt> 
 
<dt><b>NF_SLL_PROTOCOL_RARP</b></dt> 
 
<dt><b>NF_SLL_PROTOCOL_DDP</b></dt> 
 
<dt><b>NF_SLL_PROTOCOL_AARP</b></dt> 
 
<dt><b>NF_SLL_PROTOCOL_PPPCCP</b></dt> 
 
<dt><b>NF_SLL_PROTOCOL_WCP</b></dt> 
 
<dt><b>NF_SLL_PROTOCOL_8021Q</b></dt> 
 
<dt><b>NF_SLL_PROTOCOL_IPX</b></dt> 
 
<dt><b>NF_SLL_PROTOCOL_STP</b></dt> 
 
<dt><b>NF_SLL_PROTOCOL_IPv6</b></dt> 
 
<dt><b>NF_SLL_PROTOCOL_WLCCP</b></dt> 
 
<dt><b>NF_SLL_PROTOCOL_MPLS</b></dt> 
 
<dt><b>NF_SLL_PROTOCOL_PPPoED</b></dt> 
 
<dt><b>NF_SLL_PROTOCOL_PPPoES</b></dt> 
 
<dt><b>NF_SLL_PROTOCOL_8021X</b></dt> 
 
<dt><b>NF_SLL_PROTOCOL_AoE</b></dt> 
 
<dt><b>NF_SLL_PROTOCOL_80211I</b></dt> 
 
<dt><b>NF_SLL_PROTOCOL_LLDP</b></dt> 
 
<dt><b>NF_SLL_PROTOCOL_LLTD</b></dt> 
 
<dt><b>NF_SLL_PROTOCOL_LOOP</b></dt> 
 
<dt><b>NF_SLL_PROTOCOL_VLAN</b></dt> 
 
<dt><b>NF_SLL_PROTOCOL_PPPPAP</b></dt> 
 
<dt><b>NF_SLL_PROTOCOL_PPPCHAP</b></dt> 
<dd>Various supported encapsulated layer types.</dd> 
<dt><b>NF_SLL_ADDRESS_TYPE_512</b></dt> 

</dl> <h2>SEE ALSO</h2>
<p>Net::Frame::Layer</p> <h2>AUTHOR</h2>
<p>Patrice &lt;GomoR&gt; Auffret</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (c) 2006-2019, Patrice &lt;GomoR&gt; Auffret</p>
<p>You may distribute this module under the terms of the Artistic license. See LICENSE.Artistic file in the source distribution archive.</p>
