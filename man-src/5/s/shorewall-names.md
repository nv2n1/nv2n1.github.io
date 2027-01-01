---
title: "shorewall-names(5)"
name: "shorewall-names"
section: "5"
letter: "s"
url: "/docs/linux/man/5-shorewall-names/"
description: "names – Shorewall object names"
---

<p>names – Shorewall object names</p> <h2>DESCRIPTION</h2>
<p>When you define an object in Shorewall (<b>Zone</b>[1], Logical Interface, <b>ipsets</b>[2], <b>Actions</b>[3], etc., you give it a name. Shorewall names start with a letter and consist of letters, digits or underscores (&quot;_&quot;). Except for Zone names, Shorewall does not impose a limit on name length.</p>
<p>When an ipset is referenced, the name must be preceded by a plus sign (&quot;+&quot;).</p>
<p>The last character of an interface may also be a plus sign to indicate a wildcard name.</p>
<p>Physical interface names match names shown by 'ip link ls'; if the name includes an at sign (&quot;@&quot;), do not include that character or any character that follows. For example, &quot;sit1@NONE&quot; is referred to as simply 'sit1&quot;.</p> <h2>ZONE AND CHAIN NAMES</h2>
<p>For a pair of zones, Shorewall creates two Netfilter chains; one for connections in each direction. The names of these chains are formed by separating the names of the two zones by either &quot;2&quot; or &quot;-&quot;.</p>
<p>Example: Traffic from zone A to zone B would go through chain A2B (think &quot;A to B&quot;) or &quot;A-B&quot;.</p>
<p>In Shorewall 4.6, the default separator is &quot;-&quot; but you can override that by setting ZONE_SEPARATOR=&quot;2&quot; in <b>shorewall.conf</b>[4] (5).</p>

<p><br/>
<b>Note</b>
</p><p>Prior to Shorewall 4.6, the default separator was &quot;2&quot;.</p>
 <p>Zones themselves have names that begin with a letter and are composed of letters, numerals, and &quot;_&quot;. The maximum length of a name is dependent on the setting of LOGFORMAT in <b>shorewall.conf</b>[4] (5). See <b>shorewall-zones</b>[1] (5) for details.</p> <h2>USING DNS NAMES</h2>
<p><br/>
<b>Caution</b>
</p><p>I personally recommend strongly against using DNS names in Shorewall configuration files. If you use DNS names and you are called out of bed at 2:00AM because Shorewall won't start as a result of DNS problems then don't say that you were not forewarned.</p>
 <p>Host addresses in Shorewall configuration files may be specified as either IP addresses or DNS Names.</p>
<p>DNS names in iptables rules aren't nearly as useful as they first appear. When a DNS name appears in a rule, the iptables utility resolves the name to one or more IP addresses and inserts those addresses into the rule. So changes in the DNS-&gt;IP address relationship that occur after the firewall has started have absolutely no effect on the firewall's rule set.</p>
<p>For some sites, using DNS names is very risky. Here's an example:</p>
 <pre>teastep@ursa:~$ dig pop.gmail.com
; &lt;&lt;&gt;&gt; DiG 9.4.2-P1 &lt;&lt;&gt;&gt; pop.gmail.com
;; global options:  printcmd
;; Got answer:
;; -&gt;&gt;HEADER&lt;&lt;- opcode: QUERY, status: NOERROR, id: 1774
;; flags: qr rd ra; QUERY: 1, ANSWER: 3, AUTHORITY: 7, ADDITIONAL: 0
;; QUESTION SECTION:
;pop.gmail.com.               IN A
;; ANSWER SECTION:
pop.gmail.com.          <b>300</b>   IN CNAME gmail-pop.l.google.com.
gmail-pop.l.google.com. <b>300</b>   IN A     209.85.201.109
gmail-pop.l.google.com. <b>300</b>   IN A     209.85.201.111</pre> <p>Note that the TTL is 300 -- 300 seconds is only 5 minutes. So five minutes later, the answer may change!</p>
<p>So this rule may work for five minutes then suddently stop working:</p>
 <pre>#ACTION        SOURCE               DEST              PROTO             DPORT
POP(ACCEPT)    loc                  net:pop.gmail.com</pre> <p>There are two options in <b>shorewall[6].conf(5)</b>[4] that affect the use of DNS names in Shorewall[6] config files:</p>

<p>•DEFER_DNS_RESOLUTION - When set to No, DNS names are resolved at compile time; when set to Yes, DNS Names are resolved at runtime.</p>

<p>•AUTOMAKE - When set to Yes, <b>start</b>, <b>restart</b> and <b>reload</b> only result in compilation if one of the files on the CONFIG_PATH has changed since the the last compilation.</p>
<p>So by setting AUTOMAKE=Yes, and DEFER_DNS_RESOLUTION=No, compilation will only take place at boot time if a change had been make to the config but no <b>restart</b> or <b>reload</b> had taken place. This is clearly spelled out in the shorewall.conf manpage. So with these settings, so long as a 'reload' or 'restart' takes place after the Shorewall configuration is changes, there should be no DNS-related problems at boot time.</p>

<p><br/>
<b>Important</b>
</p><p>When DEFER_DNS_RESOLUTION=No and AUTOMAKE=Yes and a DNS change makes it necessary to recompile an existing firewall script, the <b>-c</b> option must be used with the <b>reload</b> or <b>restart</b> command to force recompilation.</p>
 <p>If your firewall rules include DNS names then, even if DEFER_DNS_RESOLUTION=No and AUTOMAKE=Yes:</p>

<p>•If your /etc/resolv.confis wrong then your firewall may not start.</p>

<p>•If your /etc/nsswitch.conf is wrong then your firewall may not start.</p>

<p>•If your Name Server(s) is(are) down then your firewall may not start.</p>

<p>•If your startup scripts try to start your firewall before starting your DNS server then your firewall may not start.</p>

<p>•Factors totally outside your control (your ISP's router is down for example), can prevent your firewall from starting.</p>

<p>•You must bring up your network interfaces prior to starting your firewall, or the firewall may not start.</p>
<p>Each DNS name must be fully qualified and include a minimum of two periods (although one may be trailing). This restriction is imposed by Shorewall to insure backward compatibility with existing configuration files.</p>
<p><b>Example 1. Valid DNS Names</b></p>

<p>•mail.shorewall.net</p>

<p>•shorewall.net. (note the trailing period).</p>
<p><b>Example 2. Invalid DNS Names</b></p>

<p>•mail (not fully qualified)</p>

<p>•shorewall.net (only one period)</p>
<p>DNS names may not be used as:</p>

<p>•The server address in a DNAT rule (/etc/shorewall/rules file)</p>

<p>•In the ADDRESS column of an entry in /etc/shorewall/masq.</p>

<p>•</p>

<p>•In the /etc/shorewall/nat file.</p>
<p>These restrictions are imposed by Netfilter and not by Shorewall.</p> <h2>LOGICAL INTERFACE NAMES</h2>
<p>When dealing with a complex configuration, it is often awkward to use physical interface names in the Shorewall configuration.</p>

<p>•You need to remember which interface is which.</p>

<p>•If you move the configuration to another firewall, the interface names might not be the same.</p>
<p>Beginning with Shorewall 4.4.4, you can use logical interface names which are mapped to the actual interface using the <b>physical</b> option in <b>shorewall-interfaces</b>[5] (5).</p>
<p>Here is an example:</p>
 <pre>#ZONE  INTERFACE  OPTIONS
net    <b>COM_IF </b>    dhcp,blacklist,tcpflags,optional,upnp,routefilter=0,nosmurfs,logmartians=0,<b>physical=eth0</b>
net    <b>EXT_IF</b>     dhcp,blacklist,tcpflags,optional,routefilter=0,nosmurfs,logmartians=0,proxyarp=1,<b>physical=eth2</b>
loc    <b>INT_IF </b>    dhcp,logmartians=1,routefilter=1,tcpflags,nets=172.20.1.0/24,<b>physical=eth1</b>
dmz    <b>VPS_IF </b>    logmartians=1,routefilter=0,routeback,<b>physical=venet0</b>
loc    <b>TUN_IF</b>     <b>physical=tun+</b></pre> <p>In this example, COM_IF is a logical interface name that refers to Ethernet interface eth0, EXT_IF is a logical interface name that refers to Ethernet interface eth2, and so on.</p>
<p>Here are a couple of more files from the same configuration:</p>
<p><b>shorewall-masq</b>[6] (5):</p>
 <pre>#INTERFACE SOURCE                    ADDRESS
COMMENT Masquerade Local Network
<b>COM_IF</b>     0.0.0.0/0
<b>EXT_IF </b>    !206.124.146.0/24         206.124.146.179:persistent</pre> <p><b>shorewall-providers</b>[7] (5)</p>
 <pre>#NAME   NUMBER   MARK    DUPLICATE  INTERFACE  GATEWAY         OPTIONS               COPY
Avvanta 1        0x10000 main       <b>EXT_IF </b>    206.124.146.254 loose,fallback        <b>INT_IF,VPS_IF,TUN_IF</b>
Comcast 2        0x20000 main       <b>COM_IF</b>     detect          balance               <b>INT_IF,VPS_IF,TUN_IF</b></pre> <p>Note in particular that Shorewall translates TUN_IF to tun* in the COPY column.</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>Zone</dd>
</dl>
<p>https://shorewall.org/manpages/shorewall-zones.html</p>
<dl> 
<dt> 2.</dt> 
<dd>ipsets</dd>
</dl>
<p>https://shorewall.org/manpages/ipsets.html</p>
<dl> 
<dt> 3.</dt> 
<dd>Actions</dd>
</dl>
<p>https://shorewall.org/manpages/Actions.html</p>
<dl> 
<dt> 4.</dt> 
<dd>shorewall.conf</dd>
</dl>
<p>https://shorewall.org/manpages/shorewall.conf.html</p>
<dl> 
<dt> 5.</dt> 
<dd>shorewall-interfaces</dd>
</dl>
<p>https://shorewall.org/manpages/shorewall-interfaces.html</p>
<dl> 
<dt> 6.</dt> 
<dd>shorewall-masq</dd>
</dl>
<p>https://shorewall.org/manpages/shorewall-masq.html</p>
<dl> 
<dt> 7.</dt> 
<dd>shorewall-providers</dd>
</dl>
<p>https://shorewall.org/manpages/shorewall-providers.html</p>
