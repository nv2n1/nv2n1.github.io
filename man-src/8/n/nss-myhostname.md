---
title: "nss-myhostname(8)"
name: "nss-myhostname"
section: "8"
letter: "n"
url: "/docs/linux/man/8-nss-myhostname/"
description: "nss-myhostname, libnss_myhostname.so.2 – Hostname resolution for the locally configured system hostname"
---

<p>nss-myhostname, libnss_myhostname.so.2 – Hostname resolution for the locally configured system hostname</p> <h2>SYNOPSIS</h2>
<pre><code>libnss_myhostname.so.2</code></pre><h2>DESCRIPTION</h2>
<p><b>nss-myhostname</b> is a plug-in module for the GNU Name Service Switch (NSS) functionality of the GNU C Library (<b>glibc</b>), primarily providing hostname resolution for the locally configured system hostname as returned by <b><a href="/docs/linux/man/2-gethostname/">gethostname</a></b>(2). The precise hostnames resolved by this module are:</p>

<p>•The local, configured hostname is resolved to all locally configured IP addresses ordered by their scope, or — if none are configured — the IPv4 address 127.0.0.2 (which is on the local loopback) and the IPv6 address ::1 (which is the local host).</p>

<p>•The hostnames &quot;localhost&quot; and &quot;localhost.localdomain&quot; (as well as any hostname ending in &quot;.localhost&quot; or &quot;.localhost.localdomain&quot;) are resolved to the IP addresses 127.0.0.1 and ::1.</p>

<p>•The hostname &quot;_gateway&quot; is resolved to all current default routing gateway addresses, ordered by their metric. This assigns a stable hostname to the current gateway, useful for referencing it independently of the current network configuration state.</p>

<p>•The hostname &quot;_outbound&quot; is resolved to the local IPv4 and IPv6 addresses that are most likely used for communication with other hosts. This is the preferred source addresses of default gateways if specified, or determined by requesting a routing decision to the configured default gateways from the kernel and then using the local IP addresses selected by this decision. This hostname is only available if there is at least one local default gateway configured. This assigns a stable hostname to the local outbound IP addresses, useful for referencing them independently of the current network configuration state.</p>
<p>Various software relies on an always-resolvable local hostname. When using dynamic hostnames, this is traditionally achieved by patching /etc/hosts at the same time as changing the hostname. This is problematic since it requires a writable /etc/ file system and is fragile because the file might be edited by the administrator at the same time. With <b>nss-myhostname</b> enabled, changing /etc/hosts is unnecessary, and on many systems, the file becomes entirely optional.</p>
<p>To activate the NSS modules, add &quot;myhostname&quot; to the line starting with &quot;hosts:&quot; in /etc/nsswitch.conf.</p>
<p>It is recommended to place &quot;myhostname&quot; after &quot;files&quot; and before &quot;dns&quot;. This resolves well-known hostnames like &quot;localhost&quot; and the machine hostnames locally. It is consistent with the behaviour of <b>nss-resolve</b>, and still allows overriding via /etc/hosts.</p>
<p>Please keep in mind that <b>nss-myhostname</b> (and <b>nss-resolve</b>) also resolve in the other direction — from locally attached IP addresses to hostnames. If you rely on that lookup being provided by DNS, you might want to order things differently.</p> <h2>EXAMPLE</h2>
<p>Here is an example /etc/nsswitch.conf file that enables <b>nss-myhostname</b> correctly:</p>
 <pre>passwd:         files systemd
group:          files [SUCCESS=merge] systemd
shadow:         files systemd
gshadow:        files systemd
hosts:          mymachines resolve [!UNAVAIL=return] files <b>myhostname</b> dns
networks:       files
protocols:      db files
services:       db files
ethers:         db files
rpc:            db files
netgroup:       nis</pre> <p>To test, use <b>glibc</b>'s <b><a href="/docs/linux/man/1-getent/">getent</a></b>(1) tool:</p>
 <pre>$ getent ahosts `hostname`
::1       STREAM omega
::1       DGRAM
::1       RAW
127.0.0.2       STREAM
127.0.0.2       DGRAM
127.0.0.2       RAW</pre> <p>In this case, the local hostname is <i>omega</i>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), <b><a href="/docs/linux/man/8-nss-systemd/">nss-systemd</a></b>(8), <b>nss-resolve</b>(8), <b><a href="/docs/linux/man/8-nss-mymachines/">nss-mymachines</a></b>(8), <b><a href="/docs/linux/man/5-nsswitch-conf/">nsswitch.conf</a></b>(5), <b><a href="/docs/linux/man/1-getent/">getent</a></b>(1)</p>
