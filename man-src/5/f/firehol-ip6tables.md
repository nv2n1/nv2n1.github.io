---
title: "firehol-ip6tables(5)"
name: "firehol-ip6tables"
section: "5"
letter: "f"
url: "/docs/linux/man/5-firehol-ip6tables/"
description: "firehol-iptables – include custom iptables commands"
---

<p>firehol-iptables – include custom iptables commands</p> <h2>SYNOPSIS</h2>
<p>iptables argument...</p><p>ip6tables argument...</p><h2>DESCRIPTION</h2>
<p>The iptables and ip6tables helper commands pass all of their <i>argument</i>s to the real <a href="/docs/linux/man/8-iptables/">iptables</a>(8) or <a href="/docs/linux/man/8-ip6tables/">ip6tables</a>(8) at the appropriate point during run-time.</p> <p><b>Note</b></p>
<p>When used in an interface or router, the result will not have a direct relationship to the enclosing definition as the parameters passed are only those you supply.</p> <p>You should not use /sbin/iptables or /sbin/ip6tables directly in a FireHOL configuration as they will run before FireHOL activates its firewall. This means that the commands are applied to the previously running firewall, not the new firewall, and will be lost when the new firewall is activated.</p>
<p>The iptables and ip6tables helpers are provided to allow you to hook in commands safely.</p>
<p>When using the -t option to specify a table, ensure this is the first option to iptables, otherwise “fast activation” will fail with an error message such as:</p>
<dl> 
 
<dd> <pre>iptables-restore: The -t option cannot be used in iptables-restore
    </pre> </dd>
</dl> <h2>EXAMPLES</h2>
<p>Fix LXC DHCP on same host:</p>
<dl> 
 
<dd> <pre>iptables -t mangle -A POSTROUTING -p udp --dport 68 -j CHECKSUM --checksum-fill
    </pre> </dd>
</dl> <h2>SEE ALSO</h2>
<dl> 
<dt>•</dt> 
<dd><a href="/docs/linux/man/1-firehol/">firehol</a>(1) - FireHOL program</dd> 
<dt>•</dt> 
<dd>firehol.conf(5) - FireHOL configuration</dd> 
<dt>•</dt> 
<dd><a href="http://ipset.netfilter.org/iptables.man.html">iptables(8)</a> - administration tool for IPv4 firewalls</dd> 
<dt>•</dt> 
<dd><a href="http://ipset.netfilter.org/ip6tables.man.html">ip6tables(8)</a> - administration tool for IPv6 firewalls</dd> 
<dt>•</dt> 
<dd><a href="http://firehol.org/">FireHOL Website</a></dd> 
<dt>•</dt> 
<dd><a href="http://firehol.org/firehol-manual.pdf">FireHOL Online PDF Manual</a></dd> 
<dt>•</dt> 
<dd><a href="http://firehol.org/documentation/">FireHOL Online Documentation</a></dd>
</dl> <h2>AUTHORS</h2>
<p>FireHOL Team.</p>
