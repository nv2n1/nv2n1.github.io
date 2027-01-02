---
title: "cdist-type__ufw_rule(7)"
name: "cdist-type__ufw_rule"
section: "7"
letter: "c"
url: "/docs/linux/man/7-cdist-type__ufw_rule/"
description: "cdist-type__ufw_rule – A single UFW rule"
---

<p>cdist-type__ufw_rule – A single UFW rule</p> <h2>DESCRIPTION</h2>
<p>Adds or removes a single UFW rule. This type supports adding and deleting rules for port ranges or applications.</p>
<p>Understanding what is &quot;to&quot; and what is &quot;from&quot; can be confusing. If the rule is ingress (default), then &quot;from&quot; is the remote machine and &quot;to&quot; is the local one. The opposite is true for egress traffic (--out).</p> <h2>OPTIONAL PARAMETERS</h2> <dl> 
<dt><b>state</b></dt> 
<dd>Either &quot;present&quot; or &quot;absent&quot;. Defaults to &quot;present&quot;. If &quot;absent&quot;, only removes rules that exactly match the rule expected.</dd> 
<dt><b>rule</b></dt> 
<dd>A firewall rule in UFW syntax. This is what you would usually write after <i>ufw</i> on the command line. Defaults to &quot;allow&quot; followed by the object ID. You can use either the short syntax (just allow|deny|reject|limit followed by a port or application name) or the full syntax. Do not include <i>delete</i> in your command. Set <i>--state absent</i> instead.</dd>
</dl><h2>EXAMPLES</h2> 
<pre># open port 80 (ufw allow 80)
__ufw_rule 80
# Allow mosh application (if installed)
__ufw_rule mosh
# Allow all traffic from local network (ufw allow from 10.0.0.0/24)
__ufw_rule local --rule 'allow from 10.0.0.0/24'
# Block egress traffic from port 25 to 111.55.55.55 on interface eth0
__ufw_rule block_smtp --rule 'deny out on eth0 from any port 25 to 111.55.55.55'
</pre>
<h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-ufw/">ufw</a></b>(8)</p> <h2>AUTHORS</h2>
<p>Mark Polyakov &lt;&lt;mark@markasoftware.com&gt;&gt;</p> <h2>COPYING</h2>
<p>Copyright (C) 2019 Mark Polyakov. You can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.</p> <h2>Copyright</h2>
<p>ungleich GmbH 2021</p>
