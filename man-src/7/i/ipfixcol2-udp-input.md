---
title: "ipfixcol2-udp-input(7)"
name: "ipfixcol2-udp-input"
section: "7"
letter: "i"
url: "/docs/linux/man/7-ipfixcol2-udp-input/"
description: "ipfixcol2-udp-input – UDP (input plugin)"
---

<p>ipfixcol2-udp-input - UDP (input plugin)</p> <h2>Description</h2>
<p>The plugin receives IPFIX messages over UDP transport protocol from one or more exporters and pass them into the collector. Multiple instances of the plugin can run concurrently. However, they must listen on different ports or local IP addresses.</p>
<p>Keep in mind that connection between the exporter and the collector is unreliable because of UDP and IPFIX protocol is unidirectional (the collector can only receive). Because various exporters can measure different features of flows, IPFIX specifies templates that describe structure of transmitted flow records and the collector uses these templates to interpret them. In case of connection over UDP, templates are regularly retransmitted by exporters. However, if the collector starts after an exporter, it could miss all templates and it is unable to interpret records until next retransmission. <i>In other words, it may take up to a few minutes for the</i> <i>first record to be successfully interpret</i> (depends on template retransmission interval of the exporter).</p>
<p><b>Warning</b>: One of the most common causes of lost flow records transmitted over networks using UDP protocol is an undersized receive buffer of a system socket. The actual size of the buffer your operating system provides is limited by operating system-level maximums. The plugin automatically changes default size to the maximum size during startup. However, the size is usually not optimal for monitoring high-speed network or reception from multiple exporters. It is recommended to increase the limits before the start of the collector. For the most Linux distributions, you can use, for example, following command (value in bytes):</p> 
<pre>sysctl -w net.core.rmem_max=16777216
</pre>
<h2>Example configuration</h2> 
<pre>&lt;input&gt;
    &lt;name&gt;UDP input&lt;/name&gt;
    &lt;plugin&gt;udp&lt;/plugin&gt;
    &lt;params&gt;
        &lt;localPort&gt;4739&lt;/localPort&gt;
        &lt;localIPAddress&gt;&lt;/localIPAddress&gt;
        &lt;!-- Optional parameters --&gt;
        &lt;connectionTimeout&gt;600&lt;/connectionTimeout&gt;
        &lt;templateLifeTime&gt;1800&lt;/templateLifeTime&gt;
        &lt;optionsTemplateLifeTime&gt;1800&lt;/optionsTemplateLifeTime&gt;
    &lt;/params&gt;
&lt;/input&gt;
</pre>
<h2>Parameters</h2>
<p>Mandatory parameters:</p> <dl> 
<dt><b><b>localPort</b></b></dt> 
<dd>Local port on which the plugin listens. [default: 4739]</dd> 
<dt><b><b>localIPAddress</b></b></dt> 
<dd>Local IPv4/IPv6 address on which the UDP input plugin listens. If the element is left empty, the plugin binds to all available network interfaces. The element can occur multiple times (one IP address per occurrence) to manually select multiple interfaces. [default: empty]</dd>
</dl><p>Optional parameters:</p> <dl> 
<dt><b><b>connectionTimeout</b></b></dt> 
<dd>Exporter connection timeout in seconds. If no message is received from an exporter for a specified time, the connection is considered closed and all resources (associated with the exporter) are removed, such as flow templates, etc. [default: 600]</dd> 
<dt><b><b>templateLifeTime</b>, <b>optionsTemplateLifeTime</b></b></dt> 
<dd>(Options) Template lifetime in seconds for all UDP Transport Sessions terminating at this UDP socket. (Options) Templates that are not received again within the configured lifetime become invalid. The lifetime of Templates and Options Templates should be at least three times higher than the same values configured on the corresponding exporter. [default: 1800]</dd>
</dl><h2>Author</h2>
<p>Lukáš Huták (lukas.hutak@cesnet.cz), Petr Velan (petr.velan@cesnet.cz)</p> <h2>Copyright</h2>
<p>Copyright © 2018 CESNET, z.s.p.o.</p>
