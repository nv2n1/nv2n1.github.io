---
title: "sqitch-engine-usage(3)"
name: "sqitch-engine-usage"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sqitch-engine-usage/"
description: "sqitch-engine-usage – Sqitch engine usage statement"
---

<p>sqitch-engine-usage - Sqitch engine usage statement</p> <h2>Usage</h2>
<pre>  sqitch engine
  sqitch engine [-v | --verbose]
  sqitch engine add &lt;name&gt; [engine-options]
  sqitch engine alter &lt;name&gt; [engine-options]
  sqitch engine remove &lt;name&gt;
  sqitch engine show &lt;name&gt;
</pre> <h2>Options</h2>
<pre>    -v, --verbose               be verbose; must be placed before an action
    --target     &lt;target&gt;       database target
    --registry   &lt;registry&gt;     registry schema or database
    --client     &lt;path&gt;         path to engine command-line client
 -f --plan-file  &lt;file&gt;         path to deployment plan file
    --top-dir    &lt;dir&gt;          path to directory with plan and scripts
    --extension  &lt;ext&gt;          change script file name extension
    --dir        &lt;name&gt;=&lt;path&gt;  path to named directory
    -s --set     &lt;key=value&gt;    set a database client variable
</pre>
