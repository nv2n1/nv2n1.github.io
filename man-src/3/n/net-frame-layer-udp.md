---
title: "Net::Frame::Layer::UDP(3)"
name: "net-frame-layer-udp"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-frame-layer-udp/"
description: "Net::Frame::Layer::UDP – User Datagram Protocol layer object"
---

<p>Net::Frame::Layer::UDP – User Datagram Protocol layer object</p> <h2>SYNOPSIS</h2>
<pre><code>   use Net::Frame::Layer::UDP qw(:consts);
   # Build a layer
   my $layer = Net::Frame::Layer::UDP-&gt;new(
      src      =&gt; getRandomHighPort(),
      dst      =&gt; 0,
      length   =&gt; 0,
      checksum =&gt; 0,
   );
   $layer-&gt;pack;
   print 'RAW: '.$layer-&gt;dump."\n";
   # Read a raw layer
   my $layer = Net::Frame::Layer::UDP-&gt;new(raw = $raw);
   print $layer-&gt;print."\n";
   print 'PAYLOAD: '.unpack('H*', $layer-&gt;payload)."\n"
      if $layer-&gt;payload;</code></pre><h2>DESCRIPTION</h2>
<p>This modules implements the encoding and decoding of the UDP layer.</p>
<p>RFC: ftp://ftp.rfc-editor.org/in-notes/rfc768.txt</p>
<p>See also <b>Net::Frame::Layer</b> for other attributes and methods.</p> <h2>ATTRIBUTES</h2>
<dl> 
<dt><b>src</b></dt> 
 
<dt><b>dst</b></dt> 
<dd>Source and destination ports.</dd> 
<dt><b>length</b></dt> 
<dd>The length in bytes of the datagram, including layer 7 payload (that is, layer 4 + layer 7).</dd> 
<dt><b>checksum</b></dt> 
<dd>Checksum of the datagram.</dd>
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
<dd>Computes various lengths contained within this layer.</dd> 
<dt><b>computeChecksums</b> ({ type =&gt; PROTO, src =&gt; IP, dst =&gt; IP })</dt> 
<dd>In order to compute checksums of TCP, you need to pass the protocol type (IPv4, IPv6), the source and destination IP addresses (IPv4 for IPv4, IPv6 for IPv6).</dd> 
<dt><b>getKey</b></dt> 
 
<dt><b>getKeyReverse</b></dt> 
<dd>These two methods are basically used to increase the speed when using <b>recv</b> method from <b>Net::Frame::Simple</b>. Usually, you write them when you need to write <b>match</b> method.</dd> 
<dt><b>match</b> (Net::Frame::Layer::UDP object)</dt> 
<dd>This method is mostly used internally. You pass a <b>Net::Frame::Layer::UDP</b> layer as a parameter, and it returns true if this is a response corresponding for the request, or returns false if not.</dd>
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
<p>Patrice &lt;GomoR&gt; Auffret</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (c) 2006-2019, Patrice &lt;GomoR&gt; Auffret</p>
<p>You may distribute this module under the terms of the Artistic license. See LICENSE.Artistic file in the source distribution archive.</p>
