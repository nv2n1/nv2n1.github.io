---
title: "ipfixcol2-forwarder-output(7)"
name: "ipfixcol2-forwarder-output"
section: "7"
letter: "i"
url: "/docs/linux/man/7-ipfixcol2-forwarder-output/"
description: "ipfixcol2-forwarder-output – Forwarder (output plugin)"
---

<p>ipfixcol2-forwarder-output - Forwarder (output plugin)</p> <h2>Description</h2>
<p>This plugin allows forwarding incoming flow records in IPFIX form to other collector in various modes.</p>
<p>It can be used to broadcast messages to multiple collectors (e.g. a main and a backup collector), or to distribute messages across multiple collectors (e.g. for load balancing).</p> <h2>Example configuration</h2> 
<pre>&lt;output&gt;
    &lt;name&gt;Forwarder&lt;/name&gt;
    &lt;plugin&gt;forwarder&lt;/plugin&gt;
    &lt;params&gt;
        &lt;mode&gt;roundrobin&lt;/mode&gt;
        &lt;protocol&gt;tcp&lt;/protocol&gt;
        &lt;hosts&gt;
            &lt;host&gt;
                &lt;name&gt;Subcollector 1&lt;/name&gt;
                &lt;address&gt;192.168.1.2&lt;/address&gt;
                &lt;port&gt;4739&lt;/port&gt;
            &lt;/host&gt;
            &lt;host&gt;
                &lt;name&gt;Subcollector 2&lt;/name&gt;
                &lt;address&gt;192.168.1.3&lt;/address&gt;
                &lt;port&gt;4739&lt;/port&gt;
            &lt;/host&gt;
            &lt;host&gt;
                &lt;name&gt;Subcollector 3&lt;/name&gt;
                &lt;address&gt;localhost&lt;/address&gt;
                &lt;port&gt;4739&lt;/port&gt;
            &lt;/host&gt;
        &lt;/hosts&gt;
    &lt;/params&gt;
&lt;/output&gt;
</pre>
<h2>Parameters</h2> <dl> 
<dt><b><b>mode</b></b></dt> 
<dd>Flow distribution mode. <b>RoundRobin</b> (each record will be delivered to one of hosts) or <b>All</b> (each record will be delivered to all hosts). [values: RoundRobin/All]</dd> 
<dt><b><b>protocol</b></b></dt> 
<dd>The transport protocol to use. [values: TCP/UDP]</dd> 
<dt><b><b>templatesResendSecs</b></b></dt> 
<dd>Send templates again every N seconds (UDP only). [value: number of seconds, default: 600, 0 = never]</dd> 
<dt><b><b>templatesResendPkts</b></b></dt> 
<dd>Send templates again every N packets (UDP only). [value: number of packets, default: 5000, 0 = never]</dd> 
<dt><b><b>reconnectSecs</b></b></dt> 
<dd>Attempt to reconnect every N seconds in case the connection drops (TCP only). [value: number of seconds, default: 10, 0 = don't wait]</dd> 
<dt><b><b>premadeConnections</b></b></dt> 
<dd>Keep N connections open with each host so there is no delay in connecting once a connection is needed. [value: number of connections, default: 5]</dd> 
<dt><b><b>hosts</b></b></dt> 
<dd>The receiving hosts.</dd>
</dl> <dl> 
<dt><b><b>host</b></b></dt> 

</dl> <dl> 
<dt><b><b>name</b></b></dt> 
<dd>Optional identification of the host. [value: string, default: &lt;address&gt;:&lt;port&gt;]</dd> 
<dt><b><b>address</b></b></dt> 
<dd>The address of the host. [value: IPv4/IPv6 address or a hostname]</dd> 
<dt><b><b>port</b></b></dt> 
<dd>The port to connect to. [value: port number]</dd>
</dl>
<h2>Known limitations</h2>
<p>Export time of IPFIX messages is set to the current time when forwarding. This may cause issues with data fields using deltaTime relative to the export time!</p> <h2>Author</h2>
<p>Michal Sedlak (xsedla0v@stud.fit.vutbr.cz)</p> <h2>Copyright</h2>
<p>Copyright © 2021 CESNET, z.s.p.o.</p>
