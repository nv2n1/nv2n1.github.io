---
title: "firehol-interface46(5)"
name: "firehol-interface46"
section: "5"
letter: "f"
url: "/docs/linux/man/5-firehol-interface46/"
description: "firehol-interface – interface definition"
---

<p>firehol-interface – interface definition</p> <h2>SYNOPSIS</h2>
<p>{ interface | interface46 } real-interface name rule-params</p><p>interface4 real-interface name rule-params</p><p>interface6 real-interface name rule-params</p><h2>DESCRIPTION</h2>
<p>An interface definition creates a firewall for protecting the host on which the firewall is running.</p>
<p>The default policy is DROP, so that if no subcommands are given, the firewall will just drop all incoming and outgoing traffic using this interface.</p>
<p>The behaviour of the defined interface is controlled by adding subcommands from those listed in INTERFACE SUBCOMMANDS.</p> <p><b>Note</b></p>
<p>Forwarded traffic is never matched by the interface rules, even if it was originally destined for the firewall but was redirected using NAT. Any traffic to be passed through the firewall for whatever reason must be in a router (see firehol-router(5)).</p> <p><b>Note</b></p>
<p>Writing interface4 is equivalent to writing ipv4 interface and ensures the defined interface is created only in the IPv4 firewall along with any rules within it.</p>
<p>Writing interface6 is equivalent to writing ipv6 interface and ensures the defined interface is created only in the IPv6 firewall along with any rules within it.</p>
<p>Writing interface46 is equivalent to writing both interface and ensures the defined interface is created in both the IPv4 and IPv6 firewalls. Any rules within it will also be applied to both, unless they specify otherwise.</p> <h2>PARAMETERS</h2>
<dl> 
<dt><i>real-interface</i></dt> 
<dd>This is the interface name as shown by ip link show. Generally anything <a href="/docs/linux/man/8-iptables/">iptables</a>(8) accepts is valid.</dd>
</dl> <p>The + (plus sign) after some text will match all interfaces that start with this text.</p>
<p>Multiple interfaces may be specified by enclosing them within quotes, delimited by spaces for example:</p>
<dl> 
 
<dd> <pre>interface &quot;eth0 eth1 ppp0&quot; myname
    </pre> </dd>
</dl> <dl> 
<dt><i>name</i></dt> 
<dd>This is a name for this interface. You should use short names (10 characters maximum) without spaces or other symbols.</dd>
</dl> <p>A name should be unique for all FireHOL interface and router definitions.</p> <dl> 
<dt><i>rule-params</i></dt> 
<dd>The set of rule parameters to further restrict the traffic that is matched to this interface.</dd>
</dl> <p>See firehol-params(5) for information on the parameters that can be used. Some examples:</p>
<dl> 
 
<dd> <pre>interface eth0 intranet src 192.0.2.0/24
interface eth0 internet src not &quot;${UNROUTABLE_IPS}&quot;
    </pre> </dd>
</dl>
<p>See firehol.conf(5) for an explanation of ${UNROUTABLE_IPS}.</p> <h2>SEE ALSO</h2>
<dl> 
<dt>•</dt> 
<dd><a href="/docs/linux/man/1-firehol/">firehol</a>(1) - FireHOL program</dd> 
<dt>•</dt> 
<dd>firehol.conf(5) - FireHOL configuration</dd> 
<dt>•</dt> 
<dd>firehol-params(5) - optional rule parameters</dd> 
<dt>•</dt> 
<dd>firehol-modifiers(5) - ipv4/ipv6 selection</dd> 
<dt>•</dt> 
<dd>firehol-router(5) - router definition</dd> 
<dt>•</dt> 
<dd>firehol-iptables(5) - iptables helper</dd> 
<dt>•</dt> 
<dd>firehol-masquerade(5) - masquerade helper</dd> 
<dt>•</dt> 
<dd><a href="http://firehol.org/">FireHOL Website</a></dd> 
<dt>•</dt> 
<dd><a href="http://firehol.org/firehol-manual.pdf">FireHOL Online PDF Manual</a></dd> 
<dt>•</dt> 
<dd><a href="http://firehol.org/documentation/">FireHOL Online Documentation</a></dd>
</dl> <h3>Interface Subcommands</h3>
<dl> 
<dt>•</dt> 
<dd>firehol-policy(5) - policy command</dd> 
<dt>•</dt> 
<dd>firehol-protection(5) - protection command</dd> 
<dt>•</dt> 
<dd>firehol-server(5) - server, route commands</dd> 
<dt>•</dt> 
<dd>firehol-client(5) - client command</dd> 
<dt>•</dt> 
<dd>firehol-group(5) - group command</dd>
</dl> <h2>AUTHORS</h2>
<p>FireHOL Team.</p>
