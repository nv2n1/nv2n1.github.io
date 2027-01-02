---
title: "sqitch-plan-usage(3)"
name: "sqitch-plan-usage"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sqitch-plan-usage/"
description: "sqitch-plan-usage – Sqitch plan usage statement"
---

<p>sqitch-plan-usage - Sqitch plan usage statement</p> <h2>Usage</h2>
<pre>  sqitch plan [options] [&lt;database&gt;]
</pre> <h2>Options</h2>
<p>Search options:</p>

<pre> -t --target &lt;target&gt;             database target specifying the plan
    --event                       type of event
    --change-pattern  --change    match regex against change names
    --planner-pattern --planner   match regex against committer names
 -n --max-count                   show only specified number of events
    --skip                        skip the specified number of events
    --reverse                     show events in reverse order
    --no-reverse                  don't show events in reverse order
</pre>
<p>Formatting</p>

<pre> -f --format                      show events in the specified format
    --date-format     --date      show dates in the specified format
    --color                       use ANSI colors
    --no-color                    never use ANSI colors
    --abbrev                      abbreviate change IDs
    --oneline                     shorthand for --format oneline --abbrev 6
    --headers                     show headers for plan file and project
    --no-headers                  don't show plan headers
</pre>
