---
title: "dhcp_release6(1)"
name: "dhcp_release6"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dhcp_release6/"
description: "dhcp_release6 – Release a DHCPv6 lease on a the local dnsmasq DHCP server."
---

<p>dhcp_release6 – Release a DHCPv6 lease on a the local dnsmasq DHCP server.</p> <h2>SYNOPSIS</h2>
<pre><code>dhcp_release6 --iface &lt;interface&gt; --client-id &lt;client-id&gt; --server-id server-id --iaid &lt;iaid&gt; --ip &lt;IP&gt; [--dry-run] [--help]</code></pre><h2>DESCRIPTION</h2>
<p>A utility which forces the DHCP server running on this machine to release a DHCPv6 lease.</p> <h3>OPTIONS</h3>
<dl> 
<dt>-a, --ip</dt> 
<dd>IPv6 address to release.</dd> 
<dt>-c, --client-id</dt> 
<dd>Colon-separated hex string representing DHCPv6 client id. Normally it can be found in leases file both on client and server.</dd> 
<dt>-d, --dry-run</dt> 
<dd>Print hexadecimal representation of generated DHCPv6 release packet to standard output and exit.</dd> 
<dt>-h, --help</dt> 
<dd>print usage information to standard output and exit.</dd> 
<dt>-i, --iaid</dt> 
<dd>Decimal representation of DHCPv6 IAID. Normally it can be found in leases file both on client and server.</dd> 
<dt>-n, --iface</dt> 
<dd>Network interface to send a DHCPv6 release packet from.</dd> 
<dt>-s, --server-id</dt> 
<dd>Colon-separated hex string representing DHCPv6 server id. Normally it can be found in leases file both on client and server.</dd>
</dl> <h2>NOTES</h2>
<p>MUST be run as root - will fail otherwise.</p> <h2>LIMITATIONS</h2>
<p>Only usable on IPv6 DHCP leases.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-dnsmasq/">dnsmasq</a></b>(8)</p> <h2>AUTHOR</h2>
<p>This manual page was written by Simon Kelley &lt;simon@thekelleys.org.uk&gt;.</p>
