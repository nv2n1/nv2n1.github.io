---
title: "NetPacket::IPX(3)"
name: "netpacket-ipx"
section: "3"
letter: "n"
url: "/docs/linux/man/3-netpacket-ipx/"
description: "NetPacket::IPX – Assemble and disassemble IPX packets"
---

<p>NetPacket::IPX – Assemble and disassemble IPX packets</p> <h2>VERSION</h2>
<p>version 1.8.0</p> <h2>SYNOPSIS</h2>
<pre><code>  use NetPacket::IPX;
  
  my $ipx = NetPacket::IPX-&gt;decode($raw_pkt);
  
  my $raw_pkt = $ipx-&gt;encode();
  
  my $ipx = NetPacket::IPX-&gt;new(
          tc   =&gt; 0,
          type =&gt; 1,
          
          dest_network =&gt; "00:00:00:01",
          dest_node    =&gt; "FF:FF:FF:FF:FF:FF",
          dest_socket  =&gt; 1234,
          
          src_network =&gt; "00:00:00:01",
          src_node    =&gt; "12:34:56:78:90:AB",
          src_socket  =&gt; 5678,
          
          data =&gt; "...",
  );</code></pre><h2>DESCRIPTION</h2>
<p>&quot;NetPacket::IPX&quot; is a &quot;NetPacket&quot; class for encoding and decoding IPX packets.</p> <h2>METHODS</h2> <h3>decode($raw_pkt)</h3>
<p>Decode a packet and return a &quot;NetPacket::IPX&quot; instance.</p> <h3><b>encode()</b></h3>
<p>Return the encoded form of a &quot;NetPacket::IPX&quot; instance.</p> <h3>new(%options)</h3>
<p>Construct a &quot;NetPacket::IPX&quot; instance with arbitrary contents. All arguments listed in the SYNOPSIS are mandatory.</p>
<p>Throws an exception on missing/invalid arguments.</p> <h2>INSTANCE DATA</h2>
<p>The following fields are available in a &quot;NetPacket::IPX&quot; instance:</p>
<dl> 
<dt>tc</dt> 
<dd>Traffic Control field, the number of routers an IPX packet has passed through.</dd> 
<dt>type</dt> 
<dd>Type field.</dd> 
<dt>dest_network</dt> 
<dd>Destination network number, in the format &quot;XX:XX:XX:XX&quot;.</dd> 
<dt>dest_node</dt> 
<dd>Destination node number, in the format &quot;XX:XX:XX:XX:XX:XX&quot;.</dd> 
<dt>dest_socket</dt> 
<dd>Destination socket number.</dd> 
<dt>src_network</dt> 
<dd>Source network number, in the format &quot;XX:XX:XX:XX&quot;.</dd> 
<dt>dest_node</dt> 
<dd>Source node number, in the format &quot;XX:XX:XX:XX:XX:XX&quot;.</dd> 
<dt>dest_socket</dt> 
<dd>Source socket number.</dd> 
<dt>data</dt> 
<dd>Packet payload.</dd>
</dl> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2014 Daniel Collins</p>
<p>This module is free software. You can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>AUTHOR</h2>
<p>Daniel Collins &lt;solemnwarning@solemnwarning.net&gt;</p>
