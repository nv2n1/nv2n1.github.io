---
title: "firehol-client46(5)"
name: "firehol-client46"
section: "5"
letter: "f"
url: "/docs/linux/man/5-firehol-client46/"
description: "firehol-client – client command"
---

<p>firehol-client – client command</p> <h2>SYNOPSIS</h2>
<p>{ client | client46 } service action [rule-params]</p><p>client4 service action [rule-params]</p><p>client6 service action [rule-params]</p><h2>DESCRIPTION</h2>
<p>The client subcommand defines a client of a service on an interface or router. Any <i>rule-params</i> given to a parent interface or router are inherited by the client, but are reversed.</p>
<p>For FireHOL a client is the source of a request. Even though this is more complex for some multi-socket services, to FireHOL a client always initiates the connection.</p>
<p>The <i>service</i> parameter is one of the supported service names from firehol-services(5). Multiple services may be specified, space delimited in quotes.</p>
<p>The <i>action</i> can be any of the actions listed in firehol-actions(5).</p>
<p>The <i>rule-params</i> define a set of rule parameters to further restrict the traffic that is matched to this service. See firehol-params(5) for more details.</p> <p><b>Note</b></p>
<p>Writing client4 is equivalent to writing ipv4 client and ensures this subcommand is applied only in the IPv4 firewall rules.</p>
<p>Writing client6 is equivalent to writing ipv6 client and ensures this subcommand is applied only in the IPv6 firewall rules.</p>
<p>Writing client46 is equivalent to writing both client and ensures this subcommand is applied in both the IPv4 and IPv6 firewall rules; it cannot be used as part an interface or router that is IPv4 or IPv6 only.</p>
<p>The default client inherits its behaviour from the enclosing interface or router.</p> <h2>EXAMPLES</h2>
<dl> 
 
<dd> <pre>client smtp accept
client &quot;smtp pop3&quot; accept
client smtp accept src 192.0.2.1
client smtp accept log &quot;mail packet&quot; src 192.0.2.1
    </pre> </dd>
</dl> <h2>SEE ALSO</h2>
<dl> 
<dt>•</dt> 
<dd><a href="/docs/linux/man/1-firehol/">firehol</a>(1) - FireHOL program</dd> 
<dt>•</dt> 
<dd>firehol.conf(5) - FireHOL configuration</dd> 
<dt>•</dt> 
<dd>firehol-modifiers(5) - ipv4/ipv6 selection</dd> 
<dt>•</dt> 
<dd>firehol-services(5) - services list</dd> 
<dt>•</dt> 
<dd>firehol-actions(5) - actions for rules</dd> 
<dt>•</dt> 
<dd>firehol-params(5) - optional rule parameters</dd> 
<dt>•</dt> 
<dd>firehol-server(5) - server subcommand</dd> 
<dt>•</dt> 
<dd>firehol-interface(5) - interface definition</dd> 
<dt>•</dt> 
<dd>firehol-router(5) - router definition</dd> 
<dt>•</dt> 
<dd><a href="http://firehol.org/">FireHOL Website</a></dd> 
<dt>•</dt> 
<dd><a href="http://firehol.org/firehol-manual.pdf">FireHOL Online PDF Manual</a></dd> 
<dt>•</dt> 
<dd><a href="http://firehol.org/documentation/">FireHOL Online Documentation</a></dd>
</dl> <h2>AUTHORS</h2>
<p>FireHOL Team.</p>
