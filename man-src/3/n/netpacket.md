---
title: "NetPacket(3)"
name: "netpacket"
section: "3"
letter: "n"
url: "/docs/linux/man/3-netpacket/"
description: "NetPacket – assemble/disassemble network packets at the protocol level"
---

<p>NetPacket – assemble/disassemble network packets at the protocol level</p> <h2>VERSION</h2>
<p>version 1.8.0</p> <h2>SYNOPSIS</h2>
<pre><code>    # NetPacket is a base class only</code></pre><h2>DESCRIPTION</h2>
<p>&quot;NetPacket&quot; provides a base class for a cluster of modules related to decoding and encoding of network protocols. Each &quot;NetPacket&quot; descendent module knows how to encode and decode packets for the network protocol it implements. Consult the documentation for the module in question for protocol-specific implementation.</p>
<p>Note that there is no inheritance in the &quot;NetPacket::&quot; cluster of modules other than each protocol module being a &quot;NetPacket&quot;. This was seen to be too restrictive as imposing inheritance relationships (for example between the IP, UDP and TCP protocols) would make things like tunneling or other unusual situations difficult.</p> <h2>WRITING YOUR OWN &quot;NetPacket::&quot; MODULE</h2>
<p>You are encouraged to write additional &quot;NetPacket::&quot; modules as well as improve existing ones. Contact the maintainer of the module in question with your suggestions or changes.</p>
<p>The following sections are a list of suggestions and conventions for writing a &quot;NetPacket::&quot; module.</p> <h3>Naming Conventions</h3>
<p>When creating a module in the &quot;NetPacket::&quot; namespace, it is suggested that you stick to a couple of conventions when naming packet contents. This will hopefully lead to a consistent namespace making the &quot;NetPacket::&quot; easier to use.</p>
<p>Content names are all lowercase, with underscores separating multiple words. The following abbreviations are recommended:</p>

<pre>            Word                Abbreviation
            --------------------------------
            source              src
            destination         dest
            checksum            cksum
            identifier          id
            version             ver
            protocol            proto
</pre> <h3>Required Methods</h3>
<p><b>encode()</b>, <b>decode()</b>, <b>strip()</b></p> <h3>Required Fields</h3>
<p>Every NetPacket:: object should have the following fields.</p>
<dl> 
<dt>_parent</dt> 
<dd>A link to the parent &quot;NetPacket::&quot; object in which this &quot;NetPacket::&quot; object is encaulated. This field is undefined if there is no parent object.</dd> 
<dt>_frame</dt> 
<dd>A copy of the raw data of the packet.</dd> 
<dt>data</dt> 
<dd>This field should contain the data encapsulated in the packet (i.e any headers or trailers stripped off) or undef if the packet contains no data. Note that in this sense, &quot;data&quot; is taken to mean information not relevant to the particular protocol being decoded. For example, an ARP packet contains many header fields but no data. A UDP datagram, however contains header fields and a payload.</dd>
</dl> <h2>SEE ALSO</h2>
<p>Joel Knight has a patch for NetPacket for IPv6 support available at http://www.packetmischief.ca/code/netpacket/.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (c) 2001 Tim Potter and Stephanie Wehner.</p>
<p>Copyright (c) 1995,1996,1997,1998,1999 ANU and CSIRO on behalf of the participants in the CRC for Advanced Computational Systems ('ACSys').</p>
<p>This module is free software. You can redistribute it and/or modify it under the terms of the Artistic License 2.0.</p>
<p>This program is distributed in the hope that it will be useful, but without any warranty; without even the implied warranty of merchantability or fitness for a particular purpose.</p> <h2>AUTHORS</h2>
<p>Tim Potter &lt;tpot@samba.org&gt;</p>
<p>Stephanie Wehner &lt;atrak@itsx.com&gt;</p>
<p>Yanick Champoux &lt;yanick@cpan.org&gt;</p>
