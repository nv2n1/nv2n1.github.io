---
title: "cdist-type__iptables_apply(7)"
name: "cdist-type__iptables_apply"
section: "7"
letter: "c"
url: "/docs/linux/man/7-cdist-type__iptables_apply/"
description: "cdist-type__iptables_apply – Apply the rules"
---

<p>cdist-type__iptables_apply – Apply the rules</p> <h2>DESCRIPTION</h2>
<p>This cdist type deploys an init script that triggers the configured rules and also re-applies them on configuration. Rules are written from __iptables_rule into the folder <b>/etc/iptables.d/</b>.</p>
<p>It reads all rules from the base folder as rules for IPv4. Rules in the subfolder <b>v6/</b> are IPv6 rules. Rules in the subfolder <b>all/</b> are applied to both rule tables. All files contain the arguments for a single <b>iptables</b> and/or <b>ip6tables</b> command.</p>
<p>Rules are applied in the following order: 1. All IPv4 rules 2. All IPv6 rules 2. All rules that should be applied to both tables</p>
<p>The order of the rules that will be applied are definite from the result the shell glob returns, which should be alphabetical. If rules must be applied in a special order, prefix them with a number like <b>02-some-rule</b>.</p> <h2>REQUIRED PARAMETERS</h2>
<p>None</p> <h2>OPTIONAL PARAMETERS</h2>
<p>None</p> <h2>EXAMPLES</h2>
<p>None (__iptables_apply is used by __iptables_rule automatically)</p> <h2>SEE ALSO</h2>
<p><b>cdist-type__iptables_rule</b>(7), <b><a href="/docs/linux/man/8-iptables/">iptables</a></b>(8)</p> <h2>AUTHORS</h2>
<p>Nico Schottelius &lt;&lt;nico-cdist--@--schottelius.org&gt;&gt; Matthias Stecher &lt;&lt;matthiasstecher--@--gmx.de&gt;&gt;</p> <h2>COPYING</h2>
<p>Copyright (C) 2013 Nico Schottelius. Copyright (C) 2020 Matthias Stecher. You can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.</p> <h2>Copyright</h2>
<p>ungleich GmbH 2021</p>
