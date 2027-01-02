---
title: "sqitch-revert-usage(3)"
name: "sqitch-revert-usage"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sqitch-revert-usage/"
description: "sqitch-revert-usage – Sqitch revert usage statement"
---

<p>sqitch-revert-usage - Sqitch revert usage statement</p> <h2>Usage</h2>
<pre>  sqitch revert [options] [&lt;database&gt;]
</pre> <h2>Options</h2>
<pre>    -t --target       &lt;target&gt;     database to which to connect
       --to-change    &lt;change&gt;     revert to change
    -m --modified                  revert to before the earliest modified change
    -s --set          &lt;key=value&gt;  set a database client variable
       --log-only                  log changes without running them
       --lock-timeout &lt;timeout&gt;    seconds to wait for target lock
    -y                             disable the prompt before reverting
       --registry     &lt;registry&gt;   registry schema or database
       --db-client    &lt;path&gt;       path to the engine command-line client
    -d --db-name      &lt;name&gt;       database name
    -u --db-user      &lt;user&gt;       database user name
    -h --db-host      &lt;host&gt;       database server host name
    -p --db-port      &lt;port&gt;       database server port number
    -f --plan-file    &lt;file&gt;       path to a deployment plan file
</pre>
