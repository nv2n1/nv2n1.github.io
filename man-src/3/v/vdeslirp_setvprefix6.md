---
title: "vdeslirp_setvprefix6(3)"
name: "vdeslirp_setvprefix6"
section: "3"
letter: "v"
url: "/docs/linux/man/3-vdeslirp_setvprefix6/"
description: "vdeslirp_init, vdeslirp_setvprefix, vdeslirp_setvprefix6 – simple API for slirp: configuration helpers"
---

<p>vdeslirp_init, vdeslirp_setvprefix, vdeslirp_setvprefix6 – simple API for slirp: configuration helpers</p> <h2>SYNOPSIS</h2>
<pre><code>#include *libvdeslirp.h*
#define VDE_INIT_DEFAULT 1
void vdeslirp_init(SlirpConfig *cfg, int flags);
void vdeslirp_setvprefix(SlirpConfig *cfg, int prefix);
void vdeslirp_setvprefix6(SlirpConfig *cfg, int prefix6);</code></pre><p>These functions are provided by libvdeslirp. Link with -lvdeslirp.</p><h2>DESCRIPTION</h2>
<p>These functions are configuration helpers for <b>libvdeslirp</b>(3). The fields of the SlirpConfig has been described in the <b>libvdeslirp</b>(3) manpage.</p>
<p><b>vdeslirp_init</b> clears the <b>SlirpConfig</b> configuration structure <b>cfg</b> and sets the version number. If <b>flags</b> is set to <b>VDE_INIT_DEFAULT</b> then it sets default values to all the fields of <b>cfg</b>. These default values are suitable for most applications.</p>
<dl> 
 
<dd> <pre>SLIRP configuration
version       1
ipv4-enable   1
ipv4-network  10.0.2.0
ipv4-netmask  255.255.255.0
ipv4-host     10.0.2.2
ipv6-enabled  1
ipv6-prefix   fd00::
ipv6-preflen  64
ipv6-host     fd00::2
hostname      slirp
tftp-servname (null)
tftp-path     (null)
bootfile      (null)
dhcp-start    10.0.2.15
ipv4-vDNS     10.0.2.3
ipv6-vDNS     fd00::3
vDNS-search
vdomainname   (null)
MTU(0=def)    0
MRU(0=def)    0
disable-lback 0
enable-emu    0
    </pre> </dd>
</dl>
<p>The functions <b>vdeslirp_setvprefix</b> and <b>vdeslirp_setvprefix6</b> define the netmasks and prefixes for IPv4 and IPv6. These function are usually called after the redefinition of <b>vhost</b> or <b>vhost6</b>. <b>vdeslirp_setvprefix</b> redefines the network prefix of <b>vnetwork</b>, <b>vdhcp_start</b> and <b>vnameserver</b> while <b>vdeslirp_setvprefix6</b> redefines the network prefix for <b>vprefix_addr6</b> and <b>vnameserver6</b>.</p> <h2>SEE ALSO</h2>
<p><b>libvdeslirp</b>(3)</p> <h2>BUGS</h2>
<p>Bug reports should be addressed to *info@virtualsquare.org*</p> <h2>AUTHOR</h2>
<p>VirtualSquare. Project leader: Renzo Davoli.</p>
