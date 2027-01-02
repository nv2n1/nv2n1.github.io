---
title: "sqitch-checkout-usage(3)"
name: "sqitch-checkout-usage"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sqitch-checkout-usage/"
description: "sqitch-checkout-usage – Sqitch checkout usage statement"
---

<p>sqitch-checkout-usage - Sqitch checkout usage statement</p> <h2>Usage</h2>
<pre>  sqitch checkout [options] [&lt;database&gt;] &lt;branch&gt;
</pre> <h2>Options</h2>
<pre>    -t --target &lt;target&gt;         database to which to connect
       --mode &lt;mode&gt;             deploy failure reversion mode (all, tag, or change)
       --verify                  run verify scripts after deploying each change
       --no-verify               do not run verify scripts
    -s --set        &lt;key=value&gt;  set a database client variable
    -r --set-revert &lt;key=value&gt;  set a database client revert variable
    -e --set-deploy &lt;key=value&gt;  set a database client deploy variable
       --log-only                log changes without running them
       --lock-timeout &lt;timeout&gt;  seconds to wait for target lock
    -y                           disable the prompt before reverting
       --registry   &lt;registry&gt;   registry schema or database
       --db-client  &lt;path&gt;       path to the engine command-line client
    -d --db-name    &lt;name&gt;       database name
    -u --db-user    &lt;user&gt;       database user name
    -h --db-host    &lt;host&gt;       database server host name
    -p --db-port    &lt;port&gt;       database server port number
    -f --plan-file  &lt;file&gt;       path to a deployment plan file
</pre>
