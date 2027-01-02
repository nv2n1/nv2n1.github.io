---
title: "Net::Frame::Layer::IPv6::Fragment(3)"
name: "net-frame-layer-ipv6-fragment"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-frame-layer-ipv6-fragment/"
description: "Net::Frame::Layer::IPv6::Fragment – Internet Protocol v6 Fragment Extension Header layer object"
---

<p>Net::Frame::Layer::IPv6::Fragment – Internet Protocol v6 Fragment Extension Header layer object</p> <h2>SYNOPSIS</h2>
<pre><code>   use Net::Frame::Simple;
   use Net::Frame::Layer::IPv6::Fragment;
   my $icmp = Net::Frame::Layer::IPv6::Fragment-&gt;new(
      nextHeader     =&gt; NF_IPv6_PROTOCOL_TCP,
      reserved       =&gt; 0,
      fragmentOffset =&gt; 0,
      res            =&gt; 0,
      mFlag          =&gt; 0,
      identification =&gt; 0
   );
   #
   # Read a raw layer
   #
   my $layer = Net::Frame::Layer::IPv6::Fragment-&gt;new(raw =&gt; $raw);
   print $layer-&gt;print."\n";
   print 'PAYLOAD: '.unpack('H*', $layer-&gt;payload)."\n"
      if $layer-&gt;payload;</code></pre><h2>DESCRIPTION</h2>
<p>This modules implements the encoding and decoding of the IPv6 Fragment Extension Header layer.</p>
<p>RFC: ftp://ftp.rfc-editor.org/in-notes/rfc2460.txt</p>
<p>See also <b>Net::Frame::Layer</b> for other attributes and methods.</p> <h2>ATTRIBUTES</h2>
<dl> 
<dt><b>nextHeader</b></dt> 
<dd>Protocol number of the next header after the Fragment header.</dd> 
<dt><b>reserved</b></dt> 
<dd>Not used; set to zeroes.</dd> 
<dt><b>fragmentOffset</b></dt> 
<dd>Specifies the offset, or position, in the overall message where the data in this fragment goes. It is specified in units of 8 bytes (64 bits) and used in a manner very similar to the field of the same name in the IPv4 header.</dd> 
<dt><b>res</b></dt> 
<dd>Not used; set to zeroes.</dd> 
<dt><b>mFlag</b></dt> 
<dd>Same as the flag of the same name in the IPv4 header - when set to 0, indicates the last fragment in a message; when set to 1, indicates that more fragments are yet to come in the fragmented message.</dd> 
<dt><b>identification</b></dt> 
<dd>Same as the field of the same name in the IPv4 header, but expanded to 32 bits. It contains a specific value that is common to each of the fragments belonging to a particular message, to ensure that pieces from different fragmented messages are not mixed together.</dd>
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
<p>No constants here.</p> <h2>SEE ALSO</h2>
<p>Net::Frame::Layer</p> <h2>AUTHOR</h2>
<p>Michael Vincent</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (c) 2012-2017, Michael Vincent</p>
<p>You may distribute this module under the terms of the Artistic license. See LICENSE.Artistic file in the source distribution archive.</p>
