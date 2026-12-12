---
title: "strongswan_swanctl(8)"
name: "strongswan_swanctl"
section: "8"
letter: "s"
url: "/docs/linux/man/8-strongswan_swanctl/"
description: "swanctl – strongSwan configuration, control and monitoring command line interface."
---

<p>swanctl &#8211; strongSwan configuration, control and monitoring command line interface.</p>
<h2>Synopsis</h2>
<p><i>command</i> [<i>option~</i>&#8230;] <code>-h</code> | <code>--help</code></p>
<h2>Description</h2>
<p>swanctl is a cross-platform command line utility to configure, control and monitor the strongSwan IKE daemon. It is a replacement for the aging <code>starter</code>, <code>ipsec</code> and <code>stroke</code> tools. swanctl uses a configuration file called <code>swanctl.conf</code>(5) to parse configurations and credentials. Private keys, certificates and other PKI related credentials are read from specific directories. To communicate with the IKE daemon, swanctl uses the VICI protocol, the Versatile IKE Configuration Interface. This stable interface is usable by other tools and is often preferable than scripting swanctl and parsing its output. </p>
<h2>Commands</h2>
<dl>
<dt><code>-i, --initiate</code></dt>
<dd>initiate a connection</dd>
<dt><code>-t, --terminate</code></dt>
<dd>terminate a connection</dd>
<dt><code>-R, --rekey</code></dt>
<dd>rekey an SA</dd>
<dt><code>-d, --redirect</code></dt>
<dd>redirect an IKE_SA</dd>
<dt><code>-p, --install</code></dt>
<dd>install a trap or shunt policy</dd>
<dt><code>-u, --uninstall</code></dt>
<dd>uninstall a trap or shunt policy</dd>
<dt><code>-l, --list-sas</code></dt>
<dd>list currently active IKE_SAs</dd>
<dt><code>-P, --list-pols</code></dt>
<dd>list currently installed policies</dd>
<dt><code>-b, --load-authorities</code></dt>
<dd>(re-)load certification authorities information</dd>
<dt><code>-L, --list-conns</code></dt>
<dd>list loaded configurations</dd>
<dt><code>-B, --list-authorities</code></dt>
<dd>list loaded certification authorities information</dd>
<dt><code>-x, --list-certs</code></dt>
<dd>list stored certificates</dd>
<dt><code>-A, --list-pools</code></dt>
<dd>list loaded pool configurations</dd>
<dt><code>-g, --list-algs</code></dt>
<dd>list loaded algorithms and their implementation</dd>
<dt><code>-q, --load-all</code></dt>
<dd>(re-)load credentials, pools, authorities and connections</dd>
<dt><code>-c, --load-conns</code></dt>
<dd>(re-)load connection configuration</dd>
<dt><code>-s, --load-creds</code></dt>
<dd>(re-)load credentials</dd>
<dt><code>-a, --load-pools</code></dt>
<dd>(re-)load pool configuration</dd>
<dt><code>-T, --log</code></dt>
<dd>trace logging output</dd>
<dt><code>-S, --stats</code></dt>
<dd>show daemon infos and statistics</dd>
<dt><code>-f, --flush-certs</code></dt>
<dd>flush cached certificates</dd>
<dt><code>-r, --reload-settings</code></dt>
<dd>reload <a href="/docs/linux/man/5-strongswan-conf/">strongswan.conf</a>(5) configuration</dd>
<dt><code>-v, --version</code></dt>
<dd>show daemon version information</dd>
<dt><code>-h, --help</code></dt>
<dd>show usage information</dd></dl>
<h2>See Also</h2>
<p><code>swanctl.conf</code>(5) </p>
