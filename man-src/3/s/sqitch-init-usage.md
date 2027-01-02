---
title: "sqitch-init-usage(3)"
name: "sqitch-init-usage"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sqitch-init-usage/"
description: "sqitch-init-usage – Sqitch init usage statement"
---

<p>sqitch-init-usage - Sqitch init usage statement</p> <h2>Usage</h2>
<pre>  sqitch init &lt;project&gt;
  sqitch init &lt;project&gt; --uri &lt;uri&gt;
</pre> <h2>Options</h2>
<pre>    --uri        &lt;uri&gt;          associate a URI with the project plan
    --engine     &lt;engine&gt;       database engine
    --top-dir    &lt;dir&gt;          path to directory with plan and scripts
 -f --plan-file  &lt;file&gt;         path to deployment plan file
    --target     &lt;target&gt;       database target
    --registry   &lt;registry&gt;     registry schema or database
    --client     &lt;path&gt;         path to engine command-line client
    --extension  &lt;ext&gt;          change script file name extension
    --dir        &lt;name&gt;=&lt;path&gt;  path to named directory
    -s --set     &lt;key=value&gt;    set a database client variable
</pre>
