---
title: "sqitch-rework-usage(3)"
name: "sqitch-rework-usage"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sqitch-rework-usage/"
description: "sqitch-rework-usage – Sqitch rework usage statement"
---

<p>sqitch-rework-usage - Sqitch rework usage statement</p> <h2>Usage</h2>
<pre>  sqitch rework [options] changename
</pre> <h2>Options</h2>
<pre>    -c --change --change-name &lt;name&gt;   name of the change to rework
    -r --requires             &lt;change&gt; require change
    -x --conflicts            &lt;change&gt; declare conflicting change
    -n --note                 &lt;note&gt;   a note describing the change
    -a --all                           rework the change in all plans in the project
    -e --edit --open-editor            open change scripts in an editor
       --no-edit --no-open-editor      do not open the change scripts in an editor
    -f --plan-file            &lt;file&gt;   path to a deployment plan file
</pre>
