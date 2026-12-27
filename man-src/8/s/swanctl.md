---
title: "swanctl(8)"
name: "swanctl"
section: "8"
letter: "s"
url: "/docs/linux/man/8-swanctl/"
description: "swanctl – strongSwan configuration, control and monitoring command line interface."
---

<p>swanctl – strongSwan configuration, control and monitoring command line interface.</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>swanctl</code></td> <td><i>command</i> [<i>option </i>...]</td> </tr>
</table><table> <tr> <td><code>swanctl</code></td> <td><b>-h</b> | <b>--help</b></td> </tr>
</table><h2>DESCRIPTION</h2>
<p>swanctl is a cross-platform command line utility to configure, control and monitor the strongSwan IKE daemon. It is a replacement for the aging <b>starter</b>, <b>ipsec</b> and <b>stroke</b> tools.</p>
<p>swanctl uses a configuration file called <b>swanctl.conf</b>(5) to parse configurations and credentials. Private keys, certificates and other PKI related credentials are read from specific directories.</p>
<p>To communicate with the IKE daemon, swanctl uses the VICI protocol, the Versatile IKE Configuration Interface. This stable interface is usable by other tools and is often preferable than scripting swanctl and parsing its output.</p>
 <h2>COMMANDS</h2>
<dl> 
<dt><b>-i, --initiate</b></dt> 
<dd>initiate a connection</dd> 
<dt><b>-t, --terminate</b></dt> 
<dd>terminate a connection</dd> 
<dt><b>-R, --rekey</b></dt> 
<dd>rekey an SA</dd> 
<dt><b>-d, --redirect</b></dt> 
<dd>redirect an IKE_SA</dd> 
<dt><b>-p, --install</b></dt> 
<dd>install a trap or shunt policy</dd> 
<dt><b>-U, --uninstall</b></dt> 
<dd>uninstall a trap or shunt policy</dd> 
<dt><b>-l, --list-sas</b></dt> 
<dd>list currently active IKE_SAs</dd> 
<dt><b>-P, --list-pols</b></dt> 
<dd>list currently installed policies</dd> 
<dt><b>-b, --load-authorities</b></dt> 
<dd>(re-)load certification authorities information</dd> 
<dt><b>-L, --list-conns</b></dt> 
<dd>list loaded configurations</dd> 
<dt><b>-B, --list-authorities</b></dt> 
<dd>list loaded certification authorities information</dd> 
<dt><b>-x, --list-certs</b></dt> 
<dd>list stored certificates</dd> 
<dt><b>-A, --list-pools</b></dt> 
<dd>list loaded pool configurations</dd> 
<dt><b>-g, --list-algs</b></dt> 
<dd>list loaded algorithms and their implementation</dd> 
<dt><b>-q, --load-all</b></dt> 
<dd>(re-)load credentials, pools, authorities and connections</dd> 
<dt><b>-c, --load-conns</b></dt> 
<dd>(re-)load connection configuration</dd> 
<dt><b>-s, --load-creds</b></dt> 
<dd>(re-)load credentials</dd> 
<dt><b>-a, --load-pools</b></dt> 
<dd>(re-)load pool configuration</dd> 
<dt><b>-T, --log</b></dt> 
<dd>trace logging output (levels 0 and 1 only)</dd> 
<dt><b>-S, --stats</b></dt> 
<dd>show daemon infos and statistics</dd> 
<dt><b>-f, --flush-certs</b></dt> 
<dd>flush cached certificates</dd> 
<dt><b>-r, --reload-settings</b></dt> 
<dd>reload <a href="/docs/linux/man/5-strongswan-conf/">strongswan.conf</a>(5) configuration</dd> 
<dt><b>-V, --version</b></dt> 
<dd>show daemon version information</dd> 
<dt><b>-h, --help</b></dt> 
<dd>show usage, version and plugin information</dd>
</dl> <h2>GENERAL OPTIONS</h2>
<dl> 
<dt><b>-v, --debug</b></dt> 
<dd>set debug level, default: 1</dd> 
<dt><b>-+, --options</b></dt> 
<dd>read command line options from file</dd> 
<dt><b>-u, --uri</b></dt> 
<dd>service URI to connect to</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>swanctl.conf</b>(5)</p>
