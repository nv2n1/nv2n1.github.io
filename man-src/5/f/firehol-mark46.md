---
title: "firehol-mark46(5)"
name: "firehol-mark46"
section: "5"
letter: "f"
url: "/docs/linux/man/5-firehol-mark46/"
description: "firehol-mark – set a stateful mark from the usermark group"
---

<p>firehol-mark – set a stateful mark from the usermark group</p> <h2>SYNOPSIS</h2>
<p>{ mark | mark46 } value chain rule-params</p><p>mark4 value chain rule-params</p><p>mark6 value chain rule-params</p><h2>DESCRIPTION</h2>
<p>Marks on packets can be matched by traffic shaping, routing, and firewall rules for controlling traffic.</p> <p><b>Note</b> Behaviour changed significantly in FireHOL v3 compared to earlier versions</p>
<p>There is also a mark parameter which allows matching marks within individual rules (see firehol-params(5)).</p> <p>FireHOL uses iptables masks to break the single 32-bit integer mark value into smaller groups and allows you to set and match them independently. The markdef group definitions to set this up are found in firehol-defaults.conf</p>
<p>The mark helper command sets values within the usermark group. You can set <i>value</i> between 0 (no mark) and size-1. The default size for usermark is 128, so 127 is highest <i>value</i> possible. The default usermark types are stateful+permanent, meaning the initial match will only be done on NEW packets and the mark will be restored to all packets in the connection.</p>
<p>The <i>chain</i> will be used to find traffic to mark. It can be any of the <a href="/docs/linux/man/8-iptables/">iptables</a>(8) built in chains belonging to the mangle table. The chain names are: INPUT, FORWARD, OUTPUT, PREROUTING and POSTROUTING. The names are case-sensitive.</p>
<p>The <i>rule-params</i> define a set of rule parameters to match the traffic that is to be marked within the chosen chain. See firehol-params(5) for more details.</p>
<p>Any mark commands must be declared before the first router or interface.</p> <p><b>Note</b></p>
<p>If you want to do policy based routing based on <a href="/docs/linux/man/8-iptables/">iptables</a>(8) marks, you will need to disable the Root Path Filtering on the interfaces involved (rp_filter in sysctl).</p>
<p>FireQOS will read the FireHOL mark definitions and set up suitable offsets and marks for the various groups. If you are using a different tool, you should look at the emitted firewall to determine the final masks and values to use.</p> <h2>EXAMPLES</h2>
<dl> 
 
<dd> <pre> # mark with 1, packets sent by the local machine
 mark 1 OUTPUT
 # mark with 2, packets routed by the local machine
 mark 2 FORWARD
 # mark with 3, packets routed by the local machine, sent from
 #              192.0.2.2 destined for port TCP/25 of 198.51.100.1
 mark 3 FORWARD proto tcp dport 25 dst 198.51.100.1 src 192.0.2.2
    </pre> </dd>
</dl> <h2>SEE ALSO</h2>
<dl> 
<dt>•</dt> 
<dd><a href="/docs/linux/man/1-firehol/">firehol</a>(1) - FireHOL program</dd> 
<dt>•</dt> 
<dd>firehol.conf(5) - FireHOL configuration</dd> 
<dt>•</dt> 
<dd>firehol-params(5) - optional rule parameters</dd> 
<dt>•</dt> 
<dd>firehol-connmark(5) - set a stateful mark from the connmark group</dd> 
<dt>•</dt> 
<dd><a href="http://ipset.netfilter.org/iptables.man.html">iptables(8)</a> - administration tool for IPv4 firewalls</dd> 
<dt>•</dt> 
<dd><a href="http://ipset.netfilter.org/ip6tables.man.html">ip6tables(8)</a> - administration tool for IPv6 firewalls</dd> 
<dt>•</dt> 
<dd><a href="/docs/linux/man/8-ip/">ip</a>(8) - show / manipulate routing, devices, policy routing and tunnels</dd> 
<dt>•</dt> 
<dd><a href="http://firehol.org/">FireHOL Website</a></dd> 
<dt>•</dt> 
<dd><a href="https://github.com/firehol/firehol/wiki/Working-with-MARKs">Working With Marks Wiki Page</a></dd> 
<dt>•</dt> 
<dd><a href="http://firehol.org/firehol-manual.pdf">FireHOL Online PDF Manual</a></dd> 
<dt>•</dt> 
<dd><a href="http://firehol.org/documentation/">FireHOL Online Documentation</a></dd> 
<dt>•</dt> 
<dd><a href="http://lartc.org/howto/">Linux Advanced Routing &amp; Traffic Control HOWTO</a></dd>
</dl> <h2>AUTHORS</h2>
<p>FireHOL Team.</p>
