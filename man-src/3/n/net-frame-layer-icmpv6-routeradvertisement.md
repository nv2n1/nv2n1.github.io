---
title: "Net::Frame::Layer::ICMPv6::RouterAdvertisement(3)"
name: "net-frame-layer-icmpv6-routeradvertisement"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-frame-layer-icmpv6-routeradvertisement/"
description: "Net::Frame::Layer::ICMPv6::RouterAdvertisement – ICMPv6 Router Advertisement type object"
---

<p>Net::Frame::Layer::ICMPv6::RouterAdvertisement – ICMPv6 Router Advertisement type object</p> <h2>SYNOPSIS</h2>
<pre><code>   use Net::Frame::Layer::ICMPv6::RouterAdvertisement;
   my $layer = Net::Frame::Layer::ICMPv6::RouterAdvertisement-&gt;new(
      curHopLimit   =&gt; 64,
      flags         =&gt; NF_ICMPv6_FLAG_MANAGEDADDRESSCONFIGURATION,
   );
   $layer-&gt;pack;
   print 'RAW: '.$layer-&gt;dump."\n";
   # Read a raw layer
   my $layer = Net::Frame::Layer::ICMPv6::RouterAdvertisement-&gt;new(
      raw =&gt; $raw,
   );
   print $layer-&gt;print."\n";
   print 'PAYLOAD: '.unpack('H*', $layer-&gt;payload)."\n"
      if $layer-&gt;payload;</code></pre><h2>DESCRIPTION</h2>
<p>This modules implements the encoding and decoding of the ICMPv6 Router Advertisement object.</p>
<p>See also <b>Net::Frame::Layer</b> for other attributes and methods.</p> <h2>ATTRIBUTES</h2>
<p>Refer to RFC 5175 for information on these attributes</p>
<dl> 
<dt><b>curHopLimit</b></dt> 
 
<dt><b>flags</b></dt> 
 
<dt><b>reserved</b></dt> 
 
<dt><b>routerLifetime</b></dt> 
 
<dt><b>reachableTime</b></dt> 
 
<dt><b>retransTimer</b></dt> 
 
<dt><b>options</b></dt> 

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
<p>Patrice &lt;GomoR&gt; Auffret Paolo Vanni Venegas</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (c) 2006-2019, Patrice &lt;GomoR&gt; Auffret Copyright (c) 2009-2019, Paolo Vanni Venegas</p>
<p>You may distribute this module under the terms of the Artistic license. See LICENSE.Artistic file in the source distribution archive.</p>
