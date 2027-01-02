---
title: "Net::Frame::Layer::TCP(3)"
name: "net-frame-layer-tcp"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-frame-layer-tcp/"
description: "Net::Frame::Layer::TCP – Transmission Control Protocol layer object"
---

<p>Net::Frame::Layer::TCP – Transmission Control Protocol layer object</p> <h2>SYNOPSIS</h2>
<pre><code>   use Net::Frame::Layer::TCP qw(:consts);
   # Build a layer
   my $layer = Net::Frame::Layer::TCP-&gt;new(
      src      =&gt; getRandomHighPort(),
      dst      =&gt; 0,
      seq      =&gt; getRandom32bitsInt(),
      ack      =&gt; 0,
      x2       =&gt; 0,
      off      =&gt; 0,
      flags    =&gt; NF_TCP_FLAGS_SYN,
      win      =&gt; 0xffff,
      checksum =&gt; 0,
      urp      =&gt; 0,
      options  =&gt; '',
   );
   $layer-&gt;pack;
   print 'RAW: '.$layer-&gt;dump."\n";
   # Read a raw layer
   my $layer = Net::Frame::Layer::TCP-&gt;new(raw =&gt; $raw);
   print $layer-&gt;print."\n";
   print 'PAYLOAD: '.unpack('H*', $layer-&gt;payload)."\n"
      if $layer-&gt;payload;</code></pre><h2>DESCRIPTION</h2>
<p>This modules implements the encoding and decoding of the TCP layer.</p>
<p>RFC: ftp://ftp.rfc-editor.org/in-notes/rfc793.txt</p>
<p>See also <b>Net::Frame::Layer</b> for other attributes and methods.</p> <h2>ATTRIBUTES</h2>
<dl> 
<dt><b>src</b></dt> 
 
<dt><b>dst</b></dt> 
<dd>Source and destination ports.</dd> 
<dt><b>flags</b></dt> 
<dd>TCP flags, see CONSTANTS.</dd> 
<dt><b>win</b></dt> 
<dd>The window size.</dd> 
<dt><b>seq</b></dt> 
 
<dt><b>ack</b></dt> 
<dd>Sequence and acknowledgment numbers.</dd> 
<dt><b>off</b></dt> 
<dd>The size in number of words of the TCP header.</dd> 
<dt><b>x2</b></dt> 
<dd>Reserved field.</dd> 
<dt><b>checksum</b></dt> 
<dd>The TCP header checksum.</dd> 
<dt><b>urp</b></dt> 
<dd>Urgent pointer.</dd> 
<dt><b>options</b></dt> 
<dd>TCP options, as a hexadecimal string.</dd>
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
<dt><b>getHeaderLength</b></dt> 
<dd>Returns the header length in bytes, not including TCP options.</dd> 
<dt><b>getOptionsLength</b></dt> 
<dd>Returns options length in bytes.</dd> 
<dt><b>computeLengths</b></dt> 
<dd>Computes various lengths contained within this layer.</dd> 
<dt><b>computeChecksums</b> ({ type =&gt; PROTO, src =&gt; IP, dst =&gt; IP })</dt> 
<dd>In order to compute checksums of TCP, you need to pass the protocol type (IPv4, IPv6), the source and destination IP addresses (IPv4 for IPv4, IPv6 for IPv6).</dd> 
<dt><b>getKey</b></dt> 
 
<dt><b>getKeyReverse</b></dt> 
<dd>These two methods are basically used to increase the speed when using <b>recv</b> method from <b>Net::Frame::Simple</b>. Usually, you write them when you need to write <b>match</b> method.</dd> 
<dt><b>match</b> (Net::Frame::Layer::TCP object)</dt> 
<dd>This method is mostly used internally. You pass a <b>Net::Frame::Layer::TCP</b> layer as a parameter, and it returns true if this is a response corresponding for the request, or returns false if not.</dd>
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
<p>Load them: use Net::Frame::Layer::TCP qw(:consts);</p>
<dl> 
<dt><b>NF_TCP_FLAGS_FIN</b></dt> 
 
<dt><b>NF_TCP_FLAGS_SYN</b></dt> 
 
<dt><b>NF_TCP_FLAGS_RST</b></dt> 
 
<dt><b>NF_TCP_FLAGS_PSH</b></dt> 
 
<dt><b>NF_TCP_FLAGS_ACK</b></dt> 
 
<dt><b>NF_TCP_FLAGS_URG</b></dt> 
 
<dt><b>NF_TCP_FLAGS_ECE</b></dt> 
 
<dt><b>NF_TCP_FLAGS_CWR</b></dt> 
<dd>TCP flags constants.</dd>
</dl> <h2>SEE ALSO</h2>
<p>Net::Frame::Layer</p> <h2>AUTHOR</h2>
<p>Patrice &lt;GomoR&gt; Auffret</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (c) 2006-2019, Patrice &lt;GomoR&gt; Auffret</p>
<p>You may distribute this module under the terms of the Artistic license. See LICENSE.Artistic file in the source distribution archive.</p>
