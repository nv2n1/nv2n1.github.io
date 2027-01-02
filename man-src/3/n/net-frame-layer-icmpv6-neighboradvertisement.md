---
title: "Net::Frame::Layer::ICMPv6::NeighborAdvertisement(3)"
name: "net-frame-layer-icmpv6-neighboradvertisement"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-frame-layer-icmpv6-neighboradvertisement/"
description: "Net::Frame::Layer::ICMPv6::NeighborAdvertisement – ICMPv6 Neighbor Advertisement type object"
---

<p>Net::Frame::Layer::ICMPv6::NeighborAdvertisement – ICMPv6 Neighbor Advertisement type object</p> <h2>SYNOPSIS</h2>
<pre><code>   use Net::Frame::Layer::ICMPv6::NeighborAdvertisement;
   my $layer = Net::Frame::Layer::ICMPv6::NeighborAdvertisement-&gt;new(
      flags         =&gt; NF_ICMPv6_FLAG_SOLICITED,
      reserved      =&gt; 0,
      targetAddress =&gt; '::1',
   );
   $layer-&gt;pack;
   print 'RAW: '.$layer-&gt;dump."\n";
   # Read a raw layer
   my $layer = Net::Frame::Layer::ICMPv6::NeighborAdvertisement-&gt;new(
      raw =&gt; $raw,
   );
   print $layer-&gt;print."\n";
   print 'PAYLOAD: '.unpack('H*', $layer-&gt;payload)."\n"
      if $layer-&gt;payload;</code></pre><h2>DESCRIPTION</h2>
<p>This modules implements the encoding and decoding of the ICMPv6 Neighbor Advertisement object.</p>
<p>See also <b>Net::Frame::Layer</b> for other attributes and methods.</p> <h2>ATTRIBUTES</h2>
<dl> 
<dt><b>flags</b></dt> 
<dd>ICMPv6 Neighbor Advertisement flags. See <b>CONSTANTS</b>.</dd> 
<dt><b>reserved</b></dt> 
<dd>Should be zeroed.</dd> 
<dt><b>targetAddress</b></dt> 
<dd>The IPv6 address you want to lookup (for example).</dd> 
<dt><b>options</b></dt> 
<dd>An arrayref of <b>Net::Frame::Layer::Option</b> objects.</dd>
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
<dt><b>getOptionsLength</b></dt> 
<dd>Returns the length in bytes of options, 0 if none.</dd>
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
<p>No constants here.</p> <h2>SEE ALSO</h2>
<p>Net::Frame::Layer::ICMPv6, Net::Frame::Layer</p> <h2>AUTHOR</h2>
<p>Patrice &lt;GomoR&gt; Auffret</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (c) 2006-2019, Patrice &lt;GomoR&gt; Auffret</p>
<p>You may distribute this module under the terms of the Artistic license. See LICENSE.Artistic file in the source distribution archive.</p>
