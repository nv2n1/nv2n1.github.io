---
title: "Net::Frame::Layer::IPv6::Destination(3)"
name: "net-frame-layer-ipv6-destination"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-frame-layer-ipv6-destination/"
description: "Net::Frame::Layer::IPv6::Destination – Internet Protocol v6 Destination Extension Header layer object"
---

<p>Net::Frame::Layer::IPv6::Destination – Internet Protocol v6 Destination Extension Header layer object</p> <h2>SYNOPSIS</h2>
<pre><code>   use Net::Frame::Simple;
   use Net::Frame::Layer::IPv6::Destination;
   my $ipv6eh = Net::Frame::Layer::IPv6::Destination-&gt;new(
      nextHeader =&gt; NF_IPv6_PROTOCOL_TCP,
      hdrExtLen  =&gt; 2,
      options    =&gt; []
   );
   #
   # Read a raw layer
   #
   my $layer = Net::Frame::Layer::IPv6::Destination-&gt;new(raw =&gt; $raw);
   print $layer-&gt;print."\n";
   print 'PAYLOAD: '.unpack('H*', $layer-&gt;payload)."\n"
      if $layer-&gt;payload;</code></pre><h2>DESCRIPTION</h2>
<p>This modules implements the encoding and decoding of the IPv6 Destination options Extension Header layer.</p>
<p>RFC: ftp://ftp.rfc-editor.org/in-notes/rfc2460.txt</p>
<p>See also <b>Net::Frame::Layer</b> for other attributes and methods.</p> <h2>ATTRIBUTES</h2>
<dl> 
<dt><b>nextHeader</b></dt> 
<dd>Protocol number of the next header after the Destination header.</dd> 
<dt><b>hdrExtLen</b></dt> 
<dd>The length of the Destination Options header in 8-byte units, not including the first 8 bytes of the header.</dd> 
<dt><b>options</b></dt> 
<dd>A number of <b>Net::Frame::Layer::IPv6::Option</b> objects.</dd>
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
 
<dt><b>getOptionsLength</b></dt> 
 
<dt><b>getPayloadLength</b></dt> 
 
<dt><b>print</b></dt> 
 
<dt><b>dump</b></dt> 

</dl> <h2>CONSTANTS</h2>
<p>No constants here.</p> <h2>SEE ALSO</h2>
<p>Net::Frame::Layer</p> <h2>AUTHOR</h2>
<p>Michael Vincent</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (c) 2012-2017, Michael Vincent</p>
<p>You may distribute this module under the terms of the Artistic license. See LICENSE.Artistic file in the source distribution archive.</p>
