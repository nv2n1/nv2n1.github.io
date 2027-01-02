---
title: "firehol-modifiers(5)"
name: "firehol-modifiers"
section: "5"
letter: "f"
url: "/docs/linux/man/5-firehol-modifiers/"
description: "firehol-modifiers – select IPv4 or IPv6 mode"
---

<p>firehol-modifiers – select IPv4 or IPv6 mode</p> <h2>SYNOPSIS</h2>
<p>ipv4 definition-or-command argument...</p><p>ipv6 definition-or-command argument...</p><p>[both] definition-or-command argument...</p><h2>DESCRIPTION</h2>
<p>When preceded by a modifier, any command or definition can be made to apply to IPv4 or IPv6 only.</p>
<p>Without a modifier, interface and router definitions and commands that come before either get applied to both IPv4 and IPV6.</p>
<p>Commands within an interface or router assume the same behaviour as the enclosing definition. You cannot create an IPv4 command within an IPv6 interface or router nor IPv6 within IPv4.</p>
<p>Examples:</p>
<dl> 
 
<dd> <pre> interface eth0 myboth src4 192.0.2.0/24 src6 2001:DB8::/24
   ipv4 server http accept
   ipv6 server http accept
 ipv4 interface eth0 my4only src 192.0.2.0/24
   server http accept
 ipv6 interface eth0 my6only src 2001:DB8::/24
   server http accept
    </pre> </dd>
</dl>
<p>Many definitions and commands have explicitly named variants (such as router4, router6, router46) which can be used as shorthand.</p> <h2>SEE ALSO</h2>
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
<dd>firehol-policy(5) - policy command</dd> 
<dt>•</dt> 
<dd>firehol-protection(5) - protection command</dd> 
<dt>•</dt> 
<dd>firehol-server(5) - server, route commands</dd> 
<dt>•</dt> 
<dd>firehol-client(5) - client command</dd> 
<dt>•</dt> 
<dd>firehol-group(5) - group command</dd> 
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
</dl> <h2>AUTHORS</h2>
<p>FireHOL Team.</p>
