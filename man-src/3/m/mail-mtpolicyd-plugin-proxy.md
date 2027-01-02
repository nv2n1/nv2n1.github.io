---
title: "Mail::MtPolicyd::Plugin::Proxy(3)"
name: "mail-mtpolicyd-plugin-proxy"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-mtpolicyd-plugin-proxy/"
description: "Mail::MtPolicyd::Plugin::Proxy – mtpolicyd plugin to forward request to another policy daemon"
---

<p>Mail::MtPolicyd::Plugin::Proxy – mtpolicyd plugin to forward request to another policy daemon</p> <h2>VERSION</h2>
<p>version 2.05</p> <h2>DESCRIPTION</h2>
<p>This module forwards the request to another policy daemon.</p> <h2>PARAMETERS</h2>
<dl> 
<dt>host (default: empty)</dt> 
<dd>The &lt;host&gt;:&lt;port&gt; of the target policy daemon.</dd> 
<dt>socket_path (default: empty)</dt> 
<dd>The path to the socket of the target policy daemon.</dd> 
<dt>keepalive (default: 0)</dt> 
<dd>Keep connection open across requests.</dd>
</dl> <h2>EXAMPLE</h2>
<pre>  &lt;Plugin ask-postgrey&gt;
    module = &quot;Proxy&quot;
    host=&quot;localhost:10023&quot;
  &lt;/Plugin&gt;
</pre> <h2>AUTHOR</h2>
<p>Markus Benning &lt;ich@markusbenning.de&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2014 by Markus Benning &lt;ich@markusbenning.de&gt;.</p>
<p>This is free software, licensed under:</p>

<pre>  The GNU General Public License, Version 2, June 1991
</pre>
