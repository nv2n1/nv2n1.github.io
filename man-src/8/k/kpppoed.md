---
title: "kpppoed(8)"
name: "kpppoed"
section: "8"
letter: "k"
url: "/docs/linux/man/8-kpppoed/"
description: "kpppoed – a PPPoE daemon for creating L2TPv2 Access Concentrator sessions in response to PPPoE requests"
---

<p>kpppoed – a PPPoE daemon for creating L2TPv2 Access Concentrator sessions in response to PPPoE requests</p> <h2>SYNOPSIS</h2>
<pre><code>kpppoed [ arguments ]</code></pre><h2>DESCRIPTION</h2>
<p><b>kpppoed</b> is a PPPoE (RFC 2516) server daemon for creating L2TPv2 Access Concentrator sessions. It spawns <b>kl2tpd</b> for L2TP protocol support.</p>
<p><b>kpppoed</b> and is driven by a configuration file which describes the PPPoE service to offer.</p> <h2>OPTIONS</h2>
<dl> 
<dt>-config string</dt> 
<dd>specify configuration file path (default “/etc/kpppoed/kpppoed.toml”)</dd> 
<dt>-verbose</dt> 
<dd>toggle verbose log output</dd>
</dl> <h2>CONFIGURATION</h2>
<p>The <b>kpppoed</b> file, <b>kpppoed.toml</b> is written in the TOML markup language (https://toml.io/en/).</p>
<p>It uses a small set of key:value pairs to configure the PPPoE server:</p>
<dl> 
 
<dd> <pre># ac_name is the name that kpppoed will use in the PPPoE AC Name tag sent
# in PADO packets.  If not specified it will default to &quot;kpppoed&quot;.
ac_name = &quot;MyAccessConcentrator.2000&quot;
# interface_name is the name of the network interface that kpppoed will listen
# on for PPPoE discovery packets.  It must be specified.
interface_name = &quot;eth0&quot;
# services is a list of service names that kpppoed will advertise in PADO packets
# At least one service must be specified.
services = [ &quot;serviceA&quot;, &quot;serviceB&quot;, &quot;serviceC&quot; ]
# lns_ipaddr is the IP address and port of the L2TP server to tunnel
# pppoe sessions to.  The LNS address must be specified.
lns_ipaddr = &quot;3.22.1.9:1701&quot;
    </pre> </dd>
</dl> <h2>SEE ALSO</h2>
<p><b>kpppoed.toml</b>(5), <b>kl2tpd</b>(8)</p> <h2>AUTHORS</h2>
<p>Katalix Systems, Ltd.</p>
