---
title: "Net::Frame::Layer::ICMPv6::Option(3)"
name: "net-frame-layer-icmpv6-option"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-frame-layer-icmpv6-option/"
description: "Net::Frame::Layer::ICMPv6::Option – ICMPv6 Option object"
---

<p>Net::Frame::Layer::ICMPv6::Option – ICMPv6 Option object</p> <h2>SYNOPSIS</h2>
<pre><code>   use Net::Frame::Layer::ICMPv6::Option;
   my $layer = Net::Frame::Layer::ICMPv6::Option-&gt;new(
      type   =&gt; 0,
      length =&gt; 0,
      value  =&gt; '',
   );
   $layer-&gt;pack;
   print 'RAW: '.$layer-&gt;dump."\n";
   # Read a raw layer
   my $layer = Net::Frame::Layer::ICMPv6::Option-&gt;new(
      raw =&gt; $raw,
   );
   print $layer-&gt;print."\n";
   print 'PAYLOAD: '.unpack('H*', $layer-&gt;payload)."\n"
      if $layer-&gt;payload;</code></pre><h2>DESCRIPTION</h2>
<p>This modules implements the encoding and decoding of ICMPv6 Options.</p>
<p>See also <b>Net::Frame::Layer</b> for other attributes and methods.</p> <h2>ATTRIBUTES</h2>
<dl> 
<dt><b>type</b></dt> 
<dd>The type of ICMPv6 option.</dd> 
<dt><b>length</b></dt> 
<dd>The length of ICMPv6 option (a number of bytes), including <b>type</b> and <b>length</b> fields.</dd> 
<dt><b>value</b></dt> 
<dd>The value.</dd>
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
<p>Net::Frame::Layer::ICMPv6, Net::Frame::Layer</p> <h2>AUTHOR</h2>
<p>Patrice &lt;GomoR&gt; Auffret</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (c) 2006-2019, Patrice &lt;GomoR&gt; Auffret</p>
<p>You may distribute this module under the terms of the Artistic license. See LICENSE.Artistic file in the source distribution archive.</p>
