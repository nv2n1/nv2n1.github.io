---
title: "kl2tpd(8)"
name: "kl2tpd"
section: "8"
letter: "k"
url: "/docs/linux/man/8-kl2tpd/"
description: "kl2tpd – a minimal L2TPv2 client daemon"
---

<p>kl2tpd – a minimal L2TPv2 client daemon</p> <h2>SYNOPSIS</h2>
<pre><code>kl2tpd [ arguments ]</code></pre><h2>DESCRIPTION</h2>
<p><b>kl2tpd</b> is a client/LAC-mode daemon for creating L2TPv2 (RFC 2661) tunnels and sessions.</p>
<p><b>kl2tpd</b> requires root permissions to run, and is driven by a configuration file which details the tunnel and session instances to create.</p>
<p>For further details of the configuration format, please refer to <b>kl2tpd.toml</b>(5).</p>
<p>By default, <b>kl2tpd</b> spawns the standard Linux <b>pppd</b> for PPP protocol support.</p> <h2>OPTIONS</h2>
<dl> 
<dt>-config string</dt> 
<dd>specify configuration file path (default “/etc/kl2tpd/kl2tpd.toml”)</dd> 
<dt>-null</dt> 
<dd>toggle null data plane (establish L2TP tunnel and session but do not spawn <b>pppd</b>)</dd> 
<dt>-verbose</dt> 
<dd>toggle verbose log output</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>kl2tpd.toml</b>(5), <b><a href="/docs/linux/man/8-pppd/">pppd</a></b>(8)</p> <h2>AUTHORS</h2>
<p>Katalix Systems, Ltd.</p>
