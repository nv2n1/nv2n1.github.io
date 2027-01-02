---
title: "ql2tpd(8)"
name: "ql2tpd"
section: "8"
letter: "q"
url: "/docs/linux/man/8-ql2tpd/"
description: "ql2tpd – a daemon for creating static (or quiescent) L2TPv3 tunnels and sessions"
---

<p>ql2tpd – a daemon for creating static (or quiescent) L2TPv3 tunnels and sessions</p> <h2>SYNOPSIS</h2>
<pre><code>ql2tpd [ arguments ]</code></pre><h2>DESCRIPTION</h2>
<p><b>ql2tpd</b> is a daemon for creating static L2TPv3 (RFC 3931) tunnels and sessions.</p>
<p>Static (or quiescent) tunnels and sessions implement <b></b><b><i>only</i></b><b></b> the data plane transport: the L2TP control protocol is not used. This can be useful for setting up static L2TPv3 links where host configuration is known in advance.</p>
<p>When configured to bring up static tunnel and session instances, <b>ql2tpd</b> represents a more convenient way to bring up static sessions than <b>ip l2tp</b> commands.</p>
<p>Additionally, <b>ql2tpd</b> supports the use of a periodic keep-alive packet for tunnels it is managing (controlled by the configuration file <b></b><b><i>hello_timeout</i></b><b></b> parameter).</p>
<p>This allows for the detection of tunnel failure, which will then tear down the sessions running in that tunnel. This mode of operation must only be enabled if the peer is also running <b>ql2tpd</b>.</p>
<p><b>ql2tpd</b> requires root permissions to run, and is driven by a configuration file which details the tunnel and session instances to create.</p>
<p>For further details of the configuration format, please refer to <b>ql2tpd.toml</b>(5).</p> <h2>OPTIONS</h2>
<dl> 
<dt>-config string</dt> 
<dd>specify configuration file path (default “/etc/ql2tpd/ql2tpd.toml”)</dd> 
<dt>-verbose</dt> 
<dd>toggle verbose log output</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>ql2tpd.toml</b>(5), <b><a href="/docs/linux/man/8-ip-l2tp/">ip-l2tp</a></b>(8)</p> <h2>AUTHORS</h2>
<p>Katalix Systems, Ltd.</p>
