---
title: "rexify(1)"
name: "rexify"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rexify/"
description: "$::module_name – {{ SHORT DESCRIPTION }}"
---

<p>$::module_name – {{ SHORT DESCRIPTION }}</p> <h2>DESCRIPTION</h2>
<p>{{ LONG DESCRIPTION }}</p> <h2>USAGE</h2>
<p>{{ USAGE DESCRIPTION }}</p>

<pre> include qw/&lt;%= $::module_name %&gt;/;
 task yourtask =&gt; sub {
    &lt;%= $::module_name %&gt;::example();
 };
</pre> <h2>TASKS</h2>
<dl> 
<dt>example</dt> 
<dd>This is an example Task. This task just output's the uptime of the system.</dd>
</dl>
