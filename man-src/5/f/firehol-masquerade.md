---
title: "firehol-masquerade(5)"
name: "firehol-masquerade"
section: "5"
letter: "f"
url: "/docs/linux/man/5-firehol-masquerade/"
description: "firehol-masquerade – set up masquerading (NAT) on an interface"
---

<p>firehol-masquerade – set up masquerading (NAT) on an interface</p> <h2>SYNOPSIS</h2>
<p>masquerade real-interface rule-params</p><p>masquerade [reverse] rule-params</p><h2>DESCRIPTION</h2>
<p>The masquerade helper command sets up masquerading on the output of a real network interface (as opposed to a FireHOL interface definition).</p>
<p>If a <i>real-interface</i> is specified the command should be used before any interface or router definitions. Multiple values can be given separated by whitespace, so long as they are enclosed in quotes.</p>
<p>If used within an interface definition the definition’s <i>real-interface</i> will be used.</p>
<p>If used within a router definition the definition’s outface(s) will be used, if specified. If the reverse option is given, then the definition’s inface(s) will be used, if specified.</p>
<p>Unlike most commands, masquerade does not inherit its parent definition’s <i>rule-params</i>, it only honours its own. The inface and outface parameters should not be used (<a href="/docs/linux/man/8-iptables/">iptables</a>(8) does not support inface in the POSTROUTING chain and outface will be overwritten by FireHOL using the rules above).</p> <p><b>Note</b></p>
<p>The masquerade always applies to the output of the chosen network interfaces.</p>
<p>FIREHOL_NAT will be turned on automatically (see firehol-defaults.conf(5) ) and FireHOL will enable packet-forwarding in the kernel.</p> <h2>MASQUERADING AND SNAT</h2>
<p>Masquerading is a special form of Source NAT (SNAT) that changes the source of requests when they go out and replaces their original source when they come in. This way a Linux host can become an Internet router for a LAN of clients having unroutable IP addresses. Masquerading takes care to re-map IP addresses and ports as required.</p>
<p>Masquerading is expensive compare to SNAT because it checks the IP address of the outgoing interface every time for every packet. If your host has a static IP address you should generally prefer SNAT.</p> <h2>EXAMPLES</h2>
<dl> 
 
<dd> <pre> # Before any interface or router
 masquerade eth0 src 192.0.2.0/24 dst not 192.0.2.0/24
 # In an interface definition to masquerade the output of its real-interface
 masquerade
 # In a router definition to masquerade the output of its outface
 masquerade
 # In a router definition to masquerade the output of its inface
 masquerade reverse
    </pre> </dd>
</dl> <h2>SEE ALSO</h2>
<dl> 
<dt>•</dt> 
<dd><a href="/docs/linux/man/1-firehol/">firehol</a>(1) - FireHOL program</dd> 
<dt>•</dt> 
<dd>firehol.conf(5) - FireHOL configuration</dd> 
<dt>•</dt> 
<dd>firehol-interface(5) - interface definition</dd> 
<dt>•</dt> 
<dd>firehol-router(5) - router definition</dd> 
<dt>•</dt> 
<dd>firehol-params(5) - optional rule parameters</dd> 
<dt>•</dt> 
<dd>firehol-nat(5) - nat, snat, dnat, redirect config helpers</dd> 
<dt>•</dt> 
<dd><a href="http://firehol.org/">FireHOL Website</a></dd> 
<dt>•</dt> 
<dd><a href="http://firehol.org/firehol-manual.pdf">FireHOL Online PDF Manual</a></dd> 
<dt>•</dt> 
<dd><a href="http://firehol.org/documentation/">FireHOL Online Documentation</a></dd>
</dl> <h2>AUTHORS</h2>
<p>FireHOL Team.</p>
