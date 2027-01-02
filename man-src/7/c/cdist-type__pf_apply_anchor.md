---
title: "cdist-type__pf_apply_anchor(7)"
name: "cdist-type__pf_apply_anchor"
section: "7"
letter: "c"
url: "/docs/linux/man/7-cdist-type__pf_apply_anchor/"
description: "cdist-type__pf_apply_anchor – Apply a pf(4) anchor on $__target_host"
---

<p>cdist-type__pf_apply_anchor – Apply a <a href="/docs/linux/man/4-pf/">pf</a>(4) anchor on $__target_host</p> <h2>DESCRIPTION</h2>
<p>This type is used on *BSD systems to manage anchors for the pf firewall.</p>
<p>Notice this type does not take care of copying the ruleset, that must be done by the user with, e.g. <i>__file</i>.</p> <h2>OPTIONAL PARAMETERS</h2> <dl> 
<dt><b>anchor_name</b></dt> 
<dd>The name of the anchor to apply. If not set, <i>${__object_id}</i> is used. This type requires <i>/etc/pf.d/${anchor_name}</i> to exist on <i>$__target_host</i>.</dd>
</dl><h2>EXAMPLES</h2> 
<pre># Copy anchor file to ${__target_host}
__file &quot;/etc/pf.d/80_dns&quot; --source - &lt;&lt;EOF
# Managed remotely, changes will be lost
pass quick proto {tcp,udp} from any to any port domain
EOF
# Apply the anchor
require=&quot;__file/etc/pf.d/80_dns&quot; __pf_apply_anchor 80_dns
# This is roughly equivalent to:
#   pfctl -a &quot;${anchor_name}&quot; -f &quot;/etc/pf.d/${anchor_name}&quot;
</pre>
<h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/4-pf/">pf</a></b>(4)</p> <h2>AUTHORS</h2>
<p>Evilham &lt;&lt;contact--@--evilham.com&gt;&gt; Kamila Součková &lt;&lt;coding--@--kamila.is&gt;&gt; Jake Guffey &lt;&lt;jake.guffey--@--eprotex.com&gt;&gt;</p> <h2>COPYING</h2>
<p>Copyright (C) 2020 Evilham. Copyright (C) 2016 Kamila Součková. Copyright (C) 2012 Jake Guffey. You can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.</p> <h2>Copyright</h2>
<p>ungleich GmbH 2021</p>
