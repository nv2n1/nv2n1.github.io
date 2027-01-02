---
title: "sqitch-log-usage(3)"
name: "sqitch-log-usage"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sqitch-log-usage/"
description: "sqitch-log-usage – Sqitch log usage statement"
---

<p>sqitch-log-usage - Sqitch log usage statement</p> <h2>Usage</h2>
<pre>  sqitch log [options] [&lt;database&gt;]
</pre> <h2>Options</h2>
<p>Search options:</p>

<pre> -t --target                        &lt;target&gt;  database to which to connect
    --event &lt;type&gt;                            type of event
    --change-pattern    --change    &lt;name     match regex against change names
    --committer-pattern --committer &lt;name&gt;    match regex against committer names
 -n --max-count                     &lt;count&gt;   show only specified number of events
    --skip                          &lt;number&gt;  skip the specified number of events
    --reverse                                 show events in reverse order
    --no-reverse                              don't show events in reverse order
</pre>
<p>Formatting:</p>

<pre> -f --format             &lt;format&gt;    show events in the specified format
    --date-format --date &lt;format&gt;    show dates in the specified format
    --color                          use ANSI colors
    --no-color                       never use ANSI colors
    --abbrev                         abbreviate change IDs
    --oneline                        shorthand for --format oneline --abbrev 6
    --headers                        show headers for the target
    --no-headers                     don't show target headers
</pre>
<p>Connection:</p>

<pre>     --registry   &lt;registry&gt;   registry schema or database
     --db-client  &lt;path&gt;       path to the engine command-line client
  -d --db-name    &lt;name&gt;       database name
  -u --db-user    &lt;user&gt;       database user name
  -h --db-host    &lt;host&gt;       database server host name
  -p --db-port    &lt;port&gt;       database server port number
</pre>
