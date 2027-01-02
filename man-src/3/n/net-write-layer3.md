---
title: "Net::Write::Layer3(3)"
name: "net-write-layer3"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-write-layer3/"
description: "Net::Write::Layer3 – object for a network layer (layer 3) descriptor"
---

<p>Net::Write::Layer3 – object for a network layer (layer 3) descriptor</p> <h2>SYNOPSIS</h2>
<pre><code>   use Net::Write::Layer qw(:constants);
   use Net::Write::Layer3;
   my $desc = Net::Write::Layer3-&gt;new(
      dst      =&gt; '192.168.0.1',
      protocol =&gt; NW_IPPROTO_RAW,
      family   =&gt; NW_AF_INET,
   );
   $desc-&gt;open;
   $desc-&gt;send('G'x666);
   $desc-&gt;close;</code></pre><h2>DESCRIPTION</h2>
<p>This is the class for creating a layer 3 descriptor.</p> <h2>ATTRIBUTES</h2>
<dl> 
<dt><b>dst</b></dt> 
<dd>The target IPv4 or IPv6 address we will send frames to.</dd> 
<dt><b>family</b></dt> 
<dd>Address family, see <b>Net::Write::Layer</b> CONSTANTS section.</dd> 
<dt><b>protocol</b></dt> 
<dd>Transport layer protocol to use, see <b>Net::Write::Layer</b> CONSTANTS section.</dd>
</dl> <h2>METHODS</h2>
<dl> 
<dt><b>new</b></dt> 
<dd>Object constructor. You MUST pass a valid <b>dst</b> attribute. Default values: <p>protocol: NW_IPPROTO_RAW</p> <p>family: NW_AF_INET</p> <p>Returns undef on error.</p> </dd> 
<dt><b>open</b></dt> 
<dd>Open the interface. Returns undef on error.</dd> 
<dt><b>send</b> (scalar)</dt> 
<dd>Send raw data to the network.</dd> 
<dt><b>close</b></dt> 
<dd>Close the descriptor.</dd>
</dl> <h2>CAVEATS</h2>
<p>Sending IPv6 frames does not work under BSD systems. They can't do IP_HDRINCL for IPv6. For now, only Linux supports this (at least, with a 2.6.x kernel).</p>
<p>Does not work at all under Win32 systems. They can't send frames at layer 3 (or I don't know how to do that).</p> <h2>SEE ALSO</h2>
<p>Net::Write::Layer</p> <h2>AUTHOR</h2>
<p>Patrice &lt;GomoR&gt; Auffret</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (c) 2006-2015, Patrice &lt;GomoR&gt; Auffret</p>
<p>You may distribute this module under the terms of the Artistic license. See LICENSE.Artistic file in the source distribution archive.</p>
