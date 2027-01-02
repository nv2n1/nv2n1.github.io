---
title: "cdist-type__iptables_rule(7)"
name: "cdist-type__iptables_rule"
section: "7"
letter: "c"
url: "/docs/linux/man/7-cdist-type__iptables_rule/"
description: "cdist-type__iptables_rule – Deploy iptable rulesets"
---

<p>cdist-type__iptables_rule – Deploy iptable rulesets</p> <h2>DESCRIPTION</h2>
<p>This cdist type allows you to manage iptable rules in a distribution independent manner.</p>
<p>See <b>cdist-type__iptables_apply</b>(7) for the execution order of these rules. It will be executed automaticly to apply all rules non-volaite.</p> <h2>REQUIRED PARAMETERS</h2> <dl> 
<dt><b>rule</b></dt> 
<dd>The rule to apply. Essentially an iptables command line without iptables in front of it.</dd>
</dl><h2>OPTIONAL PARAMETERS</h2> <dl> 
<dt><b>state</b></dt> 
<dd>'present' or 'absent', defaults to 'present'</dd>
</dl><h2>BOOLEAN PARAMETERS</h2>
<p>All rules without any of these parameters will be treated like <b>--v4</b> because of backward compatibility.</p> <dl> 
<dt><b>v4</b></dt> 
<dd>Explicitly set it as rule for IPv4. If IPv6 is set, too, it will be threaten like <b>--all</b>. Will be the default if nothing else is set.</dd> 
<dt><b>v6</b></dt> 
<dd>Explicitly set it as rule for IPv6. If IPv4 is set, too, it will be threaten like <b>--all</b>.</dd> 
<dt><b>all</b></dt> 
<dd>Set the rule for both IPv4 and IPv6. It will be saved separately from the other rules.</dd>
</dl><h2>EXAMPLES</h2> 
<pre># Deploy some policies
__iptables_rule policy-in  --rule &quot;-P INPUT DROP&quot;
__iptables_rule policy-out  --rule &quot;-P OUTPUT ACCEPT&quot;
__iptables_rule policy-fwd  --rule &quot;-P FORWARD DROP&quot;
# The usual established rule
__iptables_rule established  --rule &quot;-A INPUT -m state --state RELATED,ESTABLISHED -j ACCEPT&quot;
# Some service rules
__iptables_rule http  --rule &quot;-A INPUT -p tcp --dport 80 -j ACCEPT&quot;
__iptables_rule ssh   --rule &quot;-A INPUT -p tcp --dport 22 -j ACCEPT&quot;
__iptables_rule https --rule &quot;-A INPUT -p tcp --dport 443 -j ACCEPT&quot;
# Ensure some rules are not present anymore
__iptables_rule munin --rule &quot;-A INPUT -p tcp --dport 4949 -j ACCEPT&quot; \
    --state absent
# IPv4-only rule for ICMPv4
__iptables_rule icmp-v4 --v4 --rule &quot;-A INPUT -p icmp -j ACCEPT&quot;
# IPv6-only rule for ICMPv6
__iptables_rule icmp-v6 --v6 --rule &quot;-A INPUT -p icmpv6 -j ACCEPT&quot;
# doing something for the dual stack
__iptables_rule fwd-eth0-eth1 --v4 --v6 --rule &quot;-A INPUT -i eth0 -o eth1 -j ACCEPT&quot;
__iptables_rule fwd-eth1-eth0 --all --rule &quot;-A -o eth1 -i eth0 -m state --state RELATED,ESTABLISHED -j ACCEPT&quot;
</pre>
<h2>SEE ALSO</h2>
<p><b>cdist-type__iptables_apply</b>(7), <b><a href="/docs/linux/man/8-iptables/">iptables</a></b>(8)</p> <h2>AUTHORS</h2>
<p>Nico Schottelius &lt;&lt;nico-cdist--@--schottelius.org&gt;&gt; Matthias Stecher &lt;&lt;matthiasstecher--@--gmx.de&gt;&gt;</p> <h2>COPYING</h2>
<p>Copyright (C) 2013 Nico Schottelius. Copyright (C) 2020 Matthias Stecher. You can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.</p> <h2>Copyright</h2>
<p>ungleich GmbH 2021</p>
