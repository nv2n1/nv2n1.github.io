---
title: "Net::Frame::Layer::ETH(3)"
name: "net-frame-layer-eth"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-frame-layer-eth/"
description: "Net::Frame::Layer::ETH – Ethernet/802.3 layer object"
---

<p>Net::Frame::Layer::ETH – Ethernet/802.3 layer object</p> <h2>SYNOPSIS</h2>
<pre><code>   use Net::Frame::Layer::ETH qw(:consts);
   # Build a layer
   my $layer = Net::Frame::Layer::ETH-&gt;new(
      src  =&gt; '00:00:00:00:00:00',
      dst  =&gt; NF_ETH_ADDR_BROADCAST,
      type =&gt; NF_ETH_TYPE_IPv4,
   );
   $layer-&gt;pack;
   print 'RAW: '.$layer-&gt;dump."\n";
   # Read a raw layer
   my $layer = Net::Frame::Layer::ETH-&gt;new(raw =&gt; $raw);
   print $layer-&gt;print."\n";
   print 'PAYLOAD: '.unpack('H*', $layer-&gt;payload)."\n"
      if $layer-&gt;payload;</code></pre><h2>DESCRIPTION</h2>
<p>This modules implements the encoding and decoding of the Ethernet/802.3 layer.</p>
<p>RFC: ftp://ftp.rfc-editor.org/in-notes/rfc894.txt</p>
<p>See also <b>Net::Frame::Layer</b> for other attributes and methods.</p> <h2>ATTRIBUTES</h2>
<dl> 
<dt><b>src</b></dt> 
 
<dt><b>dst</b></dt> 
<dd>Source and destination MAC addresses, in classical format (00:11:22:33:44:55).</dd> 
<dt><b>type</b></dt> 
<dd>The encapsulated layer type (IPv4, IPv6 ...) for Ethernet. Values for Ethernet types are greater than 1500. If it is less than 1500 the layer is considered a 802.3 one. See http://www.iana.org/assignments/ethernet-numbers .</dd> 
<dt><b>length</b></dt> 
<dd>The length of the payload when this layer is a 802.3 one. This is the same attribute as <b>type</b>, but you cannot use it when calling <b>new</b> (you can only use it as an accessor after that).</dd>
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
<p>Load them: use Net::Frame::Layer::ETH qw(:consts);</p>
<dl> 
<dt><b>NF_ETH_ADDR_BROADCAST</b></dt> 
<dd>Ethernet broadcast address.</dd> 
<dt><b>NF_ETH_TYPE_IPv4</b></dt> 
 
<dt><b>NF_ETH_TYPE_X25</b></dt> 
 
<dt><b>NF_ETH_TYPE_ARP</b></dt> 
 
<dt><b>NF_ETH_TYPE_CGMP</b></dt> 
 
<dt><b>NF_ETH_TYPE_80211</b></dt> 
 
<dt><b>NF_ETH_TYPE_PPPIPCP</b></dt> 
 
<dt><b>NF_ETH_TYPE_RARP</b></dt> 
 
<dt><b>NF_ETH_TYPE_DDP</b></dt> 
 
<dt><b>NF_ETH_TYPE_AARP</b></dt> 
 
<dt><b>NF_ETH_TYPE_PPPCCP</b></dt> 
 
<dt><b>NF_ETH_TYPE_WCP</b></dt> 
 
<dt><b>NF_ETH_TYPE_8021Q</b></dt> 
 
<dt><b>NF_ETH_TYPE_IPX</b></dt> 
 
<dt><b>NF_ETH_TYPE_STP</b></dt> 
 
<dt><b>NF_ETH_TYPE_IPv6</b></dt> 
 
<dt><b>NF_ETH_TYPE_WLCCP</b></dt> 
 
<dt><b>NF_ETH_TYPE_MPLS</b></dt> 
 
<dt><b>NF_ETH_TYPE_PPPoED</b></dt> 
 
<dt><b>NF_ETH_TYPE_PPPoES</b></dt> 
 
<dt><b>NF_ETH_TYPE_8021X</b></dt> 
 
<dt><b>NF_ETH_TYPE_AoE</b></dt> 
 
<dt><b>NF_ETH_TYPE_80211I</b></dt> 
 
<dt><b>NF_ETH_TYPE_LLDP</b></dt> 
 
<dt><b>NF_ETH_TYPE_LLTD</b></dt> 
 
<dt><b>NF_ETH_TYPE_LOOP</b></dt> 
 
<dt><b>NF_ETH_TYPE_VLAN</b></dt> 
 
<dt><b>NF_ETH_TYPE_PPPPAP</b></dt> 
 
<dt><b>NF_ETH_TYPE_PPPCHAP</b></dt> 
<dd>Various supported Ethernet types.</dd>
</dl> <h2>SEE ALSO</h2>
<p>Net::Frame::Layer</p> <h2>AUTHOR</h2>
<p>Patrice &lt;GomoR&gt; Auffret</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (c) 2006-2019, Patrice &lt;GomoR&gt; Auffret</p>
<p>You may distribute this module under the terms of the Artistic license. See LICENSE.Artistic file in the source distribution archive.</p>
