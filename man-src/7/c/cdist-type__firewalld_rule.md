---
title: "cdist-type__firewalld_rule(7)"
name: "cdist-type__firewalld_rule"
section: "7"
letter: "c"
url: "/docs/linux/man/7-cdist-type__firewalld_rule/"
description: "cdist-type__firewalld_rule – Configure firewalld rules"
---

<p>cdist-type__firewalld_rule – Configure firewalld rules</p> <h2>DESCRIPTION</h2>
<p>This cdist type allows you to manage rules in firewalld using the <i>direct</i> way (i.e. no zone support).</p> <h2>REQUIRED PARAMETERS</h2> <dl> 
<dt><b>rule</b></dt> 
<dd>The rule to apply. Essentially an firewalld command line without firewalld in front of it.</dd> 
<dt><b>protocol</b></dt> 
<dd>Either ipv4, ipv4 or eb. See <a href="/docs/linux/man/1-firewall-cmd/">firewall-cmd</a>(1)</dd> 
<dt><b>table</b></dt> 
<dd>The table to use (like filter or nat). See <a href="/docs/linux/man/1-firewall-cmd/">firewall-cmd</a>(1).</dd> 
<dt><b>chain</b></dt> 
<dd>The chain to use (like INPUT_direct or FORWARD_direct). See <a href="/docs/linux/man/1-firewall-cmd/">firewall-cmd</a>(1).</dd> 
<dt><b>priority</b></dt> 
<dd>The priority to use (0 is topmost). See <a href="/docs/linux/man/1-firewall-cmd/">firewall-cmd</a>(1).</dd>
</dl><h2>OPTIONAL PARAMETERS</h2> <dl> 
<dt><b>state</b></dt> 
<dd>'present' or 'absent', defaults to 'present'</dd>
</dl><h2>EXAMPLES</h2> 
<pre># Allow access from entrance.place4.ungleich.ch
__firewalld_rule entrance \
    --protocol ipv4 \
    --table filter \
    --chain INPUT_direct \
    --priority 0 \
    --rule '-s entrance.place4.ungleich.ch -j ACCEPT'
# Allow forwarding of traffic from br0
__firewalld_rule vm-forward --protocol ipv4 \
    --table filter \
    --chain FORWARD_direct \
    --priority 0 \
    --rule '-i br0 -j ACCEPT'
# Ensure old rule is absent - warning, the rule part must stay the same!
__firewalld_rule vm-forward
    --protocol ipv4 \
    --table filter \
    --chain FORWARD_direct \
    --priority 0 \
    --rule '-i br0 -j ACCEPT' \
    --state absent
</pre>
<h2>SEE ALSO</h2>
<p><b>cdist-type__iptables_rule</b>(7), <b>firewalld</b>(8)</p> <h2>AUTHORS</h2>
<p>Nico Schottelius &lt;&lt;nico-cdist--@--schottelius.org&gt;&gt;</p> <h2>COPYING</h2>
<p>Copyright (C) 2015 Nico Schottelius. You can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.</p> <h2>Copyright</h2>
<p>ungleich GmbH 2021</p>
