---
title: "sqitch-show-usage(3)"
name: "sqitch-show-usage"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sqitch-show-usage/"
description: "sqitch-show-usage – Sqitch show usage statement"
---

<p>sqitch-show-usage - Sqitch show usage statement</p> <h2>Usage</h2>
<pre>  sqitch show [options] &lt;type&gt; &lt;object&gt;
</pre>
<p>&quot;&lt;type&gt;&quot; can be one of: change, tag, deploy, revert, verify</p> <h2>Options</h2>
<pre>    -t --target    &lt;target&gt;  database target specifying the plan
    -e --exists              suppress output, exit 0 when object exists
    -f --plan-file  &lt;file&gt;   path to a deployment plan file
</pre>
