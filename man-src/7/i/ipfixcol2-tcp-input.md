---
title: "ipfixcol2-tcp-input(7)"
name: "ipfixcol2-tcp-input"
section: "7"
letter: "i"
url: "/docs/linux/man/7-ipfixcol2-tcp-input/"
description: "ipfixcol2-tcp-input – TCP (input plugin)"
---

<p>ipfixcol2-tcp-input - TCP (input plugin)</p> <h2>Description</h2>
<p>The plugin receives IPFIX messages over TCP transport protocol from one or more exporters and pass them into the collector. Multiple instances of the plugin can run concurrently. However, they must listen on different ports or local IP addresses.</p>
<p>Unlike UDP, TCP is reliable transport protocol that allows exporters to detect connection or disconnection of the collector. Therefore, the issues with templates retransmission and initial period of inability to interpret flow records does not apply here.</p>
<p>Received IPFIX messages may be compressed using LZ4 stream compression. The compression is enabled on the exporter and the plugin detects it automatically.</p> <h2>Example configuration</h2> 
<pre>&lt;input&gt;
    &lt;name&gt;TCP input&lt;/name&gt;
    &lt;plugin&gt;tcp&lt;/plugin&gt;
    &lt;params&gt;
        &lt;localPort&gt;4739&lt;/localPort&gt;
        &lt;localIPAddress&gt;&lt;/localIPAddress&gt;
    &lt;/params&gt;
&lt;/input&gt;
</pre>
<h2>Parameters</h2>
<p>Mandatory parameters:</p> <dl> 
<dt><b><b>localPort</b></b></dt> 
<dd>Local port on which the plugin listens. [default: 4739]</dd> 
<dt><b><b>localIPAddress</b></b></dt> 
<dd>Local IPv4/IPv6 address on which the TCP input plugin listens. If the element is left empty, the plugin binds to all available network interfaces. The element can occur multiple times (one IP address per occurrence) to manually select multiple interfaces. [default: empty]</dd>
</dl><h2>Notes</h2>
<p>The LZ4 compression uses special format that compatible with <i>ipfixproble &lt;https://github.com/CESNET/ipfixprobe&gt;</i>.</p> <h2>Author</h2>
<p>Lukáš Huták (lukas.hutak@cesnet.cz), Petr Velan (petr.velan@cesnet.cz)</p> <h2>Copyright</h2>
<p>Copyright © 2018 CESNET, z.s.p.o.</p>
