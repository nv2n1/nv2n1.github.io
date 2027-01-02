---
title: "cdist-type__pf_ruleset(7)"
name: "cdist-type__pf_ruleset"
section: "7"
letter: "c"
url: "/docs/linux/man/7-cdist-type__pf_ruleset/"
description: "cdist-type__pf_ruleset – Copy a pf(4) ruleset to $__target_host"
---

<p>cdist-type__pf_ruleset – Copy a <a href="/docs/linux/man/4-pf/">pf</a>(4) ruleset to $__target_host</p> <h2>DESCRIPTION</h2>
<p>This type is used on *BSD systems to manage the pf firewall's ruleset.</p>
<p>It will also enable and disable the pf firewall as requested in the <i>state</i> parameter.</p> <h2>REQUIRED PARAMETERS</h2> <dl> 
<dt><b>state</b></dt> 
<dd>Either &quot;absent&quot; (no ruleset at all) or &quot;present&quot;, defaults to &quot;present&quot;.</dd>
</dl><h2>OPTIONAL PARAMETERS</h2> <dl> 
<dt><b>source</b></dt> 
<dd>Required when state is &quot;present&quot;. Defines the ruleset to load onto the $__target_host for <i><a href="/docs/linux/man/4-pf/">pf</a>(4)</i>.</dd>
</dl><h2>EXAMPLES</h2> 
<pre># Remove the current ruleset in place and disable pf
__pf_ruleset --state absent
# Enable pf with the ruleset defined in $__manifest/files/pf.conf
__pf_ruleset --state present --source $__manifest/files/pf.conf
</pre>
<h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/4-pf/">pf</a></b>(4)</p> <h2>AUTHORS</h2>
<p>Kamila Součková &lt;&lt;coding--@--kamila.is&gt;&gt; Jake Guffey &lt;&lt;jake.guffey--@--eprotex.com&gt;&gt;</p> <h2>COPYING</h2>
<p>Copyright (C) 2016 Kamila Součková. Copyright (C) 2012 Jake Guffey. You can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.</p> <h2>Copyright</h2>
<p>ungleich GmbH 2021</p>
