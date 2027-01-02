---
title: "cdist-type__check_messages(7)"
name: "cdist-type__check_messages"
section: "7"
letter: "c"
url: "/docs/linux/man/7-cdist-type__check_messages/"
description: "cdist-type__check_messages – Check messages for pattern and execute command on match."
---

<p>cdist-type__check_messages – Check messages for pattern and execute command on match.</p> <h2>DESCRIPTION</h2>
<p>Check messages for pattern and execute command on match.</p>
<p>This type is useful if you chain together multiple related types using dependencies and want to restart service if at least one type changes something.</p>
<p>For more information about messages see cdist messaging &lt;cdist-messaging.html&gt;.</p>
<p>For more information about dependencies and execution order see cdist manifest &lt;cdist-manifest.html#dependencies&gt; documentation.</p> <h2>REQUIRED PARAMETERS</h2> <dl> 
<dt><b>pattern</b></dt> 
<dd>Extended regular expression pattern for search (passed to <b>grep -E</b>).</dd> 
<dt><b>execute</b></dt> 
<dd>Command to execute on pattern match.</dd>
</dl><h2>EXAMPLES</h2> 
<pre>__check_messages munin \
    --pattern '^__(file|link|line)/etc/munin/' \
    --execute 'service munin-node restart'
</pre>
<h2>AUTHORS</h2>
<p>Ander Punnar &lt;ander-at-kvlt-dot-ee&gt;</p> <h2>COPYING</h2>
<p>Copyright (C) 2019 Ander Punnar. You can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.</p> <h2>Copyright</h2>
<p>ungleich GmbH 2021</p>
