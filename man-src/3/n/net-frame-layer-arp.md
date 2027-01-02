---
title: "Net::Frame::Layer::ARP(3)"
name: "net-frame-layer-arp"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-frame-layer-arp/"
description: "Net::Frame::Layer::ARP – Address Resolution Protocol layer object"
---

<p>Net::Frame::Layer::ARP – Address Resolution Protocol layer object</p> <h2>SYNOPSIS</h2>
<pre><code>   use Net::Frame::Layer::ARP qw(:consts);
   # Build a layer
   my $layer = Net::Frame::Layer::ARP-&gt;new(
      hType   =&gt; NF_ARP_HTYPE_ETH,
      pType   =&gt; NF_ARP_PTYPE_IPv4,
      hSize   =&gt; NF_ARP_HSIZE_ETH,
      pSize   =&gt; NF_ARP_PSIZE_IPv4,
      opCode  =&gt; NF_ARP_OPCODE_REQUEST,
      src     =&gt; '00:00:00:00:00:00',
      dst     =&gt; NF_ARP_ADDR_BROADCAST,
      srcIp   =&gt; '127.0.0.1',
      dstIp   =&gt; '127.0.0.1',
   );
   $layer-&gt;pack;
   print 'RAW: '.$layer-&gt;dump."\n";
   # Read a raw layer
   my $layer = Net::Frame::Layer::ARP-&gt;new(raw =&gt; $raw);
   print $layer-&gt;print."\n";
   print 'PAYLOAD: '.unpack('H*', $layer-&gt;payload)."\n"
      if $layer-&gt;payload;</code></pre><h2>DESCRIPTION</h2>
<p>This modules implements the encoding and decoding of the ARP layer.</p>
<p>RFC: ftp://ftp.rfc-editor.org/in-notes/rfc826.txt</p>
<p>See also <b>Net::Frame::Layer</b> for other attributes and methods.</p> <h2>ATTRIBUTES</h2>
<dl> 
<dt><b>hType</b></dt> 
 
<dt><b>pType</b></dt> 
<dd>Hardware and protocol address types.</dd> 
<dt><b>hSize</b></dt> 
 
<dt><b>pSize</b></dt> 
<dd>Hardware and protocol address sizes in bytes.</dd> 
<dt><b>opCode</b></dt> 
<dd>The operation code number to perform.</dd> 
<dt><b>src</b></dt> 
 
<dt><b>dst</b></dt> 
<dd>Source and destination hardware addresses.</dd> 
<dt><b>srcIp</b></dt> 
 
<dt><b>dstIp</b></dt> 
<dd>Source and destination IP addresses.</dd>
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
<dt><b>getKey</b></dt> 
 
<dt><b>getKeyReverse</b></dt> 
<dd>These two methods are basically used to increase the speed when using <b>recv</b> method from <b>Net::Frame::Simple</b>. Usually, you write them when you need to write <b>match</b> method.</dd> 
<dt><b>match</b> (Net::Frame::Layer::ARP object)</dt> 
<dd>This method is mostly used internally. You pass a <b>Net::Frame::Layer::ARP</b> layer as a parameter, and it returns true if this is a response corresponding for the request, or returns false if not.</dd>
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
<p>Load them: use Net::Frame::Layer::ARP qw(:consts);</p>
<dl> 
<dt><b>NF_ARP_HTYPE_ETH</b></dt> 
<dd>Hardware address types.</dd> 
<dt><b>NF_ARP_PTYPE_IPv4</b></dt> 
 
<dt><b>NF_ARP_PTYPE_IPv6</b></dt> 
<dd>Protocol address types.</dd> 
<dt><b>NF_ARP_HSIZE_ETH</b></dt> 
<dd>Hardware address sizes.</dd> 
<dt><b>NF_ARP_PSIZE_IPv4</b></dt> 
 
<dt><b>NF_ARP_PSIZE_IPv6</b></dt> 
<dd>Protocol address sizes.</dd> 
<dt><b>NF_ARP_OPCODE_REQUEST</b></dt> 
 
<dt><b>NF_ARP_OPCODE_REPLY</b></dt> 
<dd>Operation code numbers.</dd> 
<dt><b>NF_ARP_ADDR_BROADCAST</b></dt> 
<dd>Broadcast address for <b>src</b> or <b>dst</b> attributes.</dd>
</dl> <h2>SEE ALSO</h2>
<p>Net::Frame::Layer</p> <h2>AUTHOR</h2>
<p>Patrice &lt;GomoR&gt; Auffret</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (c) 2006-2019, Patrice &lt;GomoR&gt; Auffret</p>
<p>You may distribute this module under the terms of the Artistic license. See LICENSE.Artistic file in the source distribution archive.</p>
