---
title: "sqitch-verify-usage(3)"
name: "sqitch-verify-usage"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sqitch-verify-usage/"
description: "sqitch-verify-usage – Sqitch verify usage statement"
---

<p>sqitch-verify-usage - Sqitch verify usage statement</p> <h2>Usage</h2>
<pre>  sqitch verify [options] [&lt;database&gt;]
</pre> <h2>Options</h2>
<pre>    -t --target      &lt;target&gt;     database to which to connect
       --from-change &lt;change&gt;     verify from change
       --to-change   &lt;change&gt;     verify to change
    -s --set         &lt;key=value&gt;  set a database client variable
       --registry    &lt;registry&gt;   registry schema or database
       --db-client   &lt;path&gt;       path to the engine command-line client
    -d --db-name     &lt;name&gt;       database name
    -u --db-user     &lt;user&gt;       database user name
    -h --db-host     &lt;host&gt;       database server host name
    -p --db-port     &lt;port&gt;       database server port number
    -f --plan-file  &lt;file&gt;        path to a deployment plan file
</pre>
