---
title: "sqitch-target-usage(3)"
name: "sqitch-target-usage"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sqitch-target-usage/"
description: "sqitch-target-usage – Sqitch target usage statement"
---

<p>sqitch-target-usage - Sqitch target usage statement</p> <h2>Usage</h2>
<pre>  sqitch target
  sqitch target [-v | --verbose]
  sqitch target add &lt;name&gt; &lt;uri&gt; [target-options]
  sqitch target alter &lt;name&gt; [target-options]
  sqitch target remove &lt;name&gt;
  sqitch target rename &lt;old&gt; &lt;new&gt;
  sqitch target show &lt;name&gt;
</pre> <h2>Options</h2>
<pre>    -v, --verbose               be verbose; must be placed before an action
    --uri        &lt;uri&gt;          database URI
    --registry   &lt;registry&gt;     registry schema or database
    --client     &lt;path&gt;         path to engine command-line client
 -f --plan-file  &lt;file&gt;         path to deployment plan file
    --top-dir    &lt;dir&gt;          path to directory with plan and scripts
    --extension  &lt;ext&gt;          change script file name extension
    --dir        &lt;name&gt;=&lt;path&gt;  path to named directory
    -s --set     &lt;key=value&gt;    set a database client variable
</pre>
