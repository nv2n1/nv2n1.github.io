---
title: "firehol-router46(5)"
name: "firehol-router46"
section: "5"
letter: "f"
url: "/docs/linux/man/5-firehol-router46/"
description: "firehol-router – create a router definition"
---

<p>firehol-router – create a router definition</p> <h2>SYNOPSIS</h2>
<p>{ router | router46 } name rule-params</p><p>router4 name rule-params</p><p>router6 name rule-params</p><h2>DESCRIPTION</h2>
<p>A router definition consists of a set of rules for traffic passing through the host running the firewall.</p>
<p>The default policy for router definitions is RETURN, meaning packets are not dropped by any particular router. Packets not matched by any router are dropped at the end of the firewall.</p>
<p>The behaviour of the defined router is controlled by adding subcommands from those listed in ROUTER SUBCOMMANDS.</p> <p><b>Note</b></p>
<p>Writing router4 is equivalent to writing ipv4 router and ensures the defined router is created only in the IPv4 firewall along with any rules within it.</p>
<p>Writing router6 is equivalent to writing ipv6 router and ensures the defined router is created only in the IPv6 firewall along with any rules within it.</p>
<p>Writing router46 is equivalent to writing both router and ensures the defined router is created in both the IPv4 and IPv6 firewalls. Any rules within it will also be applied to both, unless they specify otherwise.</p> <h2>PARAMETERS</h2>
<dl> 
<dt><i>name</i></dt> 
<dd>This is a name for this router. You should use short names (10 characters maximum) without spaces or other symbols.</dd>
</dl> <p>A name should be unique for all FireHOL interface and router definitions.</p> <dl> 
<dt><i>rule-params</i></dt> 
<dd>The set of rule parameters to further restrict the traffic that is matched to this router.</dd>
</dl> <p>See firehol-params(5) for information on the parameters that can be used. Some examples:</p>
<dl> 
 
<dd> <pre>router mylan inface ppp+ outface eth0 src not ${UNROUTABLE_IPS}
router myrouter
    </pre> </dd>
</dl>
<p>See firehol.conf(5) for an explanation of ${UNROUTABLE_IPS}.</p> <h2>WORKING WITH ROUTERS</h2>
<p>Routers create stateful <a href="/docs/linux/man/8-iptables/">iptables</a>(8) rules which match traffic in both directions.</p>
<p>To match some client or server traffic, the input/output interface or source/destination of the request must be specified. All inface/outface and src/dst firehol-params(5) can be given on the router statement (in which case they will be applied to all subcommands for the router) or just within the subcommands of the router.</p>
<p>For example, to define a router which matches requests from any PPP interface and destined for eth0, and on this allowing HTTP servers (on eth0) to be accessed by clients (from PPP) and SMTP clients (from eth0) to access any servers (on PPP):</p>
<dl> 
 
<dd> <pre>router mylan inface ppp+ outface eth0
  server http accept
  client smtp accept
    </pre> </dd>
</dl> <p><b>Note</b></p>
<p>The client subcommand reverses any optional rule parameters passed to the router, in this case the inface and outface.</p> <p>Equivalently, to define a router which matches all forwarded traffic and within the the router allow HTTP servers on eth0 to be accessible to PPP and any SMTP servers on PPP to be accessible from eth0:</p>
<dl> 
 
<dd> <pre>router mylan
  server http accept inface ppp+ outface eth0
  server smtp accept inface eth0 outface ppp
    </pre> </dd>
</dl> <p><b>Note</b></p>
<p>In this instance two server subcommands are used since there are no parameters on the router to reverse. Avoid the use of the client subcommand in routers unless the inputs and outputs are defined as part of the router.</p> <p>Any number of routers can be defined and the traffic they match can overlap. Since the default policy is RETURN, any traffic that is not matched by any rules in one will proceed to the next, in order, until none are left.</p> <h2>SEE ALSO</h2>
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
<dd>firehol-interface(5) - interface definition</dd> 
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
</dl> <h3>Router Subcommands</h3>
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
<dt>•</dt> 
<dd>firehol-tcpmss(5) - tcpmss helper</dd>
</dl> <h2>AUTHORS</h2>
<p>FireHOL Team.</p>
