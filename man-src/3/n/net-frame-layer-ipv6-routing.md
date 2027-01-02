---
title: "Net::Frame::Layer::IPv6::Routing(3)"
name: "net-frame-layer-ipv6-routing"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-frame-layer-ipv6-routing/"
description: "Net::Frame::Layer::IPv6::Routing – Internet Protocol v6 Routing Extension Header layer object"
---

<p>Net::Frame::Layer::IPv6::Routing – Internet Protocol v6 Routing Extension Header layer object</p> <h2>SYNOPSIS</h2>
<pre><code>   use Net::Frame::Simple;
   use Net::Frame::Layer::IPv6::Routing;
   my $icmp = Net::Frame::Layer::IPv6::Routing-&gt;new(
      nextHeader   =&gt; NF_IPv6_PROTOCOL_TCP
      hdrExtLen    =&gt; 2
      routingType  =&gt; 0,
      segmentsLeft =&gt; 1,
      reserved     =&gt; 0,
      addresses    =&gt; ['::1']
   );
   #
   # Read a raw layer
   #
   my $layer = Net::Frame::Layer::IPv6::Routing-&gt;new(raw =&gt; $raw);
   print $layer-&gt;print."\n";
   print 'PAYLOAD: '.unpack('H*', $layer-&gt;payload)."\n"
      if $layer-&gt;payload;</code></pre><h2>DESCRIPTION</h2>
<p>This modules implements the encoding and decoding of the IPv6 Routing Extension Header layer.</p>
<p>RFC: ftp://ftp.rfc-editor.org/in-notes/rfc2460.txt</p>
<p>See also <b>Net::Frame::Layer</b> for other attributes and methods.</p> <h2>ATTRIBUTES</h2>
<dl> 
<dt><b>nextHeader</b></dt> 
<dd>Protocol number of the next header after the Routing header.</dd> 
<dt><b>hdrExtLen</b></dt> 
<dd>The length of the Routing header in 8-byte units, not including the first 8 bytes of the header. For a Routing Type of 0, this value is thus two times the number addresses embedded in the header.</dd> 
<dt><b>routingType</b></dt> 
<dd>This field allows multiple routing types to be defined; at present, the only value used is 0.</dd> 
<dt><b>segmentsLeft</b></dt> 
<dd>Specifies the number of explicitly-named nodes remaining in the route until the destination.</dd> 
<dt><b>reserved</b></dt> 
<dd>Not used; set to zeroes.</dd> 
<dt><b>addresses</b></dt> 
<dd>A set of IPv6 addresses that specify the route to be used.</dd>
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
<dt><b>computeLengths</b></dt> 
<dd>Computes <b>hdrExtLen</b> and <b>segmentsLeft</b> based on number of <b>addresses</b>.</dd> 
<dt><b>computeSegmentsLeft</b> (0 | 1)</dt> 
<dd>Disable (0) or enable (1) automatic computing of <b>segmentsLeft</b> by the <b>computeLengths</b> method. Default is enabled.</dd>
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
<p>Net::Frame::Layer</p> <h2>AUTHOR</h2>
<p>Michael Vincent</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (c) 2012-2017, Michael Vincent</p>
<p>You may distribute this module under the terms of the Artistic license. See LICENSE.Artistic file in the source distribution archive.</p>
