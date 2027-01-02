---
title: "sqitch-status-usage(3)"
name: "sqitch-status-usage"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sqitch-status-usage/"
description: "sqitch-status-usage – Sqitch status usage statement"
---

<p>sqitch-status-usage - Sqitch status usage statement</p> <h2>Usage</h2>
<pre>  sqitch status [options] [&lt;database&gt;]
</pre> <h2>Options</h2>
<pre>    -t --target &lt;target&gt;       database to which to connect
          --project &lt;project&gt;  project for which to retrieve the status
       --show-changes          include a list of deployed changes
       --show-tags             include a list of applied tags
       --date-format &lt;format&gt;  display dates using the specified format
       --registry   &lt;registry&gt; registry schema or database
       --db-client  &lt;path&gt;     path to the engine command-line client
    -d --db-name    &lt;name&gt;     database name
    -u --db-user    &lt;user&gt;     database user name
    -h --db-host    &lt;host&gt;     database server host name
    -p --db-port    &lt;port&gt;     database server port number
    -f --plan-file  &lt;file&gt;     path to a deployment plan file
</pre>
