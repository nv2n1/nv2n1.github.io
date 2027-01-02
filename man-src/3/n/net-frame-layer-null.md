---
title: "Net::Frame::Layer::NULL(3)"
name: "net-frame-layer-null"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-frame-layer-null/"
description: "Net::Frame::Layer::NULL – BSD loopback layer object"
---

<p>Net::Frame::Layer::NULL – BSD loopback layer object</p> <h2>SYNOPSIS</h2>
<pre><code>   use Net::Frame::Layer::NULL qw(:consts);
   # Build a layer
   my $layer = Net::Frame::Layer::NULL-&gt;new(
      type =&gt; NF_NULL_TYPE_IPv4,
   );
   $layer-&gt;pack;
   print 'RAW: '.$layer-&gt;dump."\n";
   # Read a raw layer
   my $layer = Net::Frame::Layer::NULL-&gt;new(raw =&gt; $raw);
   print $layer-&gt;print."\n";
   print 'PAYLOAD: '.unpack('H*', $layer-&gt;payload)."\n"
      if $layer-&gt;payload;</code></pre><h2>DESCRIPTION</h2>
<p>This modules implements the encoding and decoding of the BSD loopback layer.</p>
<p>See also <b>Net::Frame::Layer</b> for other attributes and methods.</p> <h2>ATTRIBUTES</h2>
<dl> 
<dt><b>type</b></dt> 
<dd>Stores the type of encapsulated layer.</dd>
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
<p>Load them: use Net::Frame::Layer::NULL qw(:consts);</p>
<dl> 
<dt><b>NF_NULL_TYPE_IPv4</b></dt> 
 
<dt><b>NF_NULL_TYPE_ARP</b></dt> 
 
<dt><b>NF_NULL_TYPE_CGMP</b></dt> 
 
<dt><b>NF_NULL_TYPE_80211</b></dt> 
 
<dt><b>NF_NULL_TYPE_DDP</b></dt> 
 
<dt><b>NF_NULL_TYPE_AARP</b></dt> 
 
<dt><b>NF_NULL_TYPE_WCP</b></dt> 
 
<dt><b>NF_NULL_TYPE_8021Q</b></dt> 
 
<dt><b>NF_NULL_TYPE_IPX</b></dt> 
 
<dt><b>NF_NULL_TYPE_STP</b></dt> 
 
<dt><b>NF_NULL_TYPE_IPv6</b></dt> 
 
<dt><b>NF_NULL_TYPE_WLCCP</b></dt> 
 
<dt><b>NF_NULL_TYPE_PPPoED</b></dt> 
 
<dt><b>NF_NULL_TYPE_PPPoES</b></dt> 
 
<dt><b>NF_NULL_TYPE_8021X</b></dt> 
 
<dt><b>NF_NULL_TYPE_AoE</b></dt> 
 
<dt><b>NF_NULL_TYPE_LLDP</b></dt> 
 
<dt><b>NF_NULL_TYPE_LOOP</b></dt> 
 
<dt><b>NF_NULL_TYPE_VLAN</b></dt> 
 
<dt><b>NF_NULL_TYPE_ETH</b></dt> 
<dd>Various supported encapsulated layer types.</dd>
</dl> <h2>SEE ALSO</h2>
<p>Net::Frame::Layer</p> <h2>AUTHOR</h2>
<p>Patrice &lt;GomoR&gt; Auffret</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (c) 2006-2019, Patrice &lt;GomoR&gt; Auffret</p>
<p>You may distribute this module under the terms of the Artistic license. See LICENSE.Artistic file in the source distribution archive.</p>
