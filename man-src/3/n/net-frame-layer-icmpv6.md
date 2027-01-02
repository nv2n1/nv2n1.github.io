---
title: "Net::Frame::Layer::ICMPv6(3)"
name: "net-frame-layer-icmpv6"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-frame-layer-icmpv6/"
description: "Net::Frame::Layer::ICMPv6 – Internet Control Message Protocol v6 layer object"
---

<p>Net::Frame::Layer::ICMPv6 – Internet Control Message Protocol v6 layer object</p> <h2>SYNOPSIS</h2>
<pre><code>   use Net::Frame::Simple;
   use Net::Frame::Layer::ICMPv6 qw(:consts);
   my $icmp = Net::Frame::Layer::ICMPv6-&gt;new(
      type     =&gt; NF_ICMPv6_TYPE_ECHO_REQUEST,
      code     =&gt; NF_ICMPv6_CODE_ZERO,
      checksum =&gt; 0,
   );
   # Build an ICMPv6 echo-request
   use Net::Frame::Layer::ICMPv6::Echo;
   my $echo = Net::Frame::Layer::ICMPv6::Echo-&gt;new(payload =&gt; 'echo');
   my $echoReq = Net::Frame::Simple-&gt;new(layers =&gt; [ $icmp, $echo ]);
   print $echoReq-&gt;print."\n";
   # Build an ICMPv6 neighbor-solicitation
   use Net::Frame::Layer::ICMPv6::NeighborSolicitation;
   my $solicit = Net::Frame::Layer::ICMPv6::NeighborSolicitation-&gt;new(
      targetAddress =&gt; $targetIpv6Address,
   );
   $icmp-&gt;type(NF_ICMPv6_TYPE_NEIGHBORSOLICITATION);
   my $nsReq = Net::Frame::Simple-&gt;new(layers =&gt; [ $icmp, $solicit ]);
   print $nsReq-&gt;print."\n";
   #
   # Read a raw layer
   #
   my $layer = Net::Frame::Layer::ICMPv6-&gt;new(raw =&gt; $raw);
   print $layer-&gt;print."\n";
   print 'PAYLOAD: '.unpack('H*', $layer-&gt;payload)."\n"
      if $layer-&gt;payload;</code></pre><h2>DESCRIPTION</h2>
<p>This modules implements the encoding and decoding of the ICMPv6 layer.</p>
<p>RFC: http://www.rfc-editor.org/rfc/rfc4861.txt</p>
<p>RFC: http://www.rfc-editor.org/rfc/rfc4389.txt</p>
<p>RFC: http://www.rfc-editor.org/rfc/rfc4191.txt</p>
<p>RFC: http://www.rfc-editor.org/rfc/rfc3775.txt</p>
<p>RFC: http://www.rfc-editor.org/rfc/rfc2463.txt</p>
<p>RFC: http://www.rfc-editor.org/rfc/rfc2461.txt</p>
<p>RFC: http://www.rfc-editor.org/rfc/rfc2460.txt</p>
<p>See also <b>Net::Frame::Layer</b> for other attributes and methods.</p> <h2>ATTRIBUTES</h2>
<dl> 
<dt><b>type</b></dt> 
 
<dt><b>code</b></dt> 
<dd>Type and code fields. See <b>CONSTANTS</b>.</dd> 
<dt><b>checksum</b></dt> 
<dd>The checksum of ICMPv6 header.</dd>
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
<dt><b>computeChecksums</b></dt> 
<dd>Computes the ICMPv6 checksum.</dd> 
<dt><b>getKey</b></dt> 
 
<dt><b>getKeyReverse</b></dt> 
<dd>These two methods are basically used to increase the speed when using <b>recv</b> method from <b>Net::Frame::Simple</b>. Usually, you write them when you need to write <b>match</b> method.</dd> 
<dt><b>match</b> (Net::Frame::Layer::ICMPv6 object)</dt> 
<dd>This method is mostly used internally. You pass a <b>Net::Frame::Layer::ICMPv6</b> layer as a parameter, and it returns true if this is a response corresponding for the request, or returns false if not.</dd>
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
<p>Load them: use Net::Frame::Layer::ICMPv6 qw(:consts);</p>
<p>Various types and codes for ICMPv6 header.</p>
<dl> 
<dt><b>NF_ICMPv6_CODE_ZERO</b></dt> 
 
<dt><b>NF_ICMPv6_TYPE_DESTUNREACH</b></dt> 
 
<dt><b>NF_ICMPv6_CODE_NOROUTE</b></dt> 
 
<dt><b>NF_ICMPv6_CODE_ADMINPROHIBITED</b></dt> 
 
<dt><b>NF_ICMPv6_CODE_NOTASSIGNED</b></dt> 
 
<dt><b>NF_ICMPv6_CODE_ADDRESSUNREACH</b></dt> 
 
<dt><b>NF_ICMPv6_CODE_PORTUNREACH</b></dt> 
 
<dt><b>NF_ICMPv6_CODE_FAILPOLICY</b></dt> 
 
<dt><b>NF_ICMPv6_CODE_REJECTROUTE</b></dt> 
 
<dt><b>NF_ICMPv6_TYPE_TOOBIG</b></dt> 
 
<dt><b>NF_ICMPv6_TYPE_TIMEEXCEED</b></dt> 
 
<dt><b>NF_ICMPv6_CODE_HOPLIMITEXCEED</b></dt> 
 
<dt><b>NF_ICMPv6_CODE_FRAGREASSEMBLYEXCEEDED</b></dt> 
 
<dt><b>NF_ICMPv6_TYPE_PARAMETERPROBLEM</b></dt> 
 
<dt><b>NF_ICMPv6_CODE_ERRONEOUSHERDERFIELD</b></dt> 
 
<dt><b>NF_ICMPv6_CODE_UNKNOWNNEXTHEADER</b></dt> 
 
<dt><b>NF_ICMPv6_CODE_UNKNOWNOPTION</b></dt> 
 
<dt><b>NF_ICMPv6_TYPE_ECHO_REQUEST</b></dt> 
 
<dt><b>NF_ICMPv6_TYPE_ECHO_REPLY</b></dt> 
 
<dt><b>NF_ICMPv6_TYPE_MLDQUERY</b></dt> 
 
<dt><b>NF_ICMPv6_TYPE_MLDREPORTv1</b></dt> 
 
<dt><b>NF_ICMPv6_TYPE_MLDDONE</b></dt> 
 
<dt><b>NF_ICMPv6_TYPE_ROUTERSOLICITATION</b></dt> 
 
<dt><b>NF_ICMPv6_TYPE_ROUTERADVERTISEMENT</b></dt> 
 
<dt><b>NF_ICMPv6_TYPE_NEIGHBORSOLICITATION</b></dt> 
 
<dt><b>NF_ICMPv6_TYPE_NEIGHBORADVERTISEMENT</b></dt> 
 
<dt><b>NF_ICMPv6_TYPE_MLDREPORTv2</b></dt> 
 
<dt><b>NF_ICMPv6_OPTION_SOURCELINKLAYERADDRESS</b></dt> 
 
<dt><b>NF_ICMPv6_OPTION_TARGETLINKLAYERADDRESS</b></dt> 
 
<dt><b>NF_ICMPv6_OPTION_PREFIXINFORMATION</b></dt> 
 
<dt><b>NF_ICMPv6_OPTION_REDIRECTEDHEADER</b></dt> 
 
<dt><b>NF_ICMPv6_OPTION_MTU</b></dt> 

</dl>
<p>Various flags for some ICMPv6 messages.</p>
<dl> 
<dt><b>NF_ICMPv6_FLAG_ROUTER</b></dt> 
 
<dt><b>NF_ICMPv6_FLAG_SOLICITED</b></dt> 
 
<dt><b>NF_ICMPv6_FLAG_OVERRIDE</b></dt> 
 
<dt><b>NF_ICMPv6_FLAG_MANAGEDADDRESSCONFIGURATION</b></dt> 
 
<dt><b>NF_ICMPv6_FLAG_OTHERCONFIGURATION</b></dt> 
 
<dt><b>NF_ICMPv6_FLAG_MOBILEIPv6HOMEAGENT</b></dt> 
 
<dt><b>NF_ICMPv6_FLAG_ROUTERSELECTIONPREFHIGH</b></dt> 
 
<dt><b>NF_ICMPv6_FLAG_ROUTERSELECTIONPREFMEDIUM</b></dt> 
 
<dt><b>NF_ICMPv6_FLAG_ROUTERSELECTIONPREFLOW</b></dt> 
 
<dt><b>NF_ICMPv6_FLAG_ROUTERSELECTIONPREFRESERVED</b></dt> 
 
<dt><b>NF_ICMPv6_FLAG_NEIGHBORDISCOVERYPROXY</b></dt> 

</dl> <h2>SEE ALSO</h2>
<p>Net::Frame::Layer</p> <h2>AUTHOR</h2>
<p>Patrice &lt;GomoR&gt; Auffret</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (c) 2006-2019, Patrice &lt;GomoR&gt; Auffret</p>
<p>You may distribute this module under the terms of the Artistic license. See LICENSE.Artistic file in the source distribution archive.</p>
