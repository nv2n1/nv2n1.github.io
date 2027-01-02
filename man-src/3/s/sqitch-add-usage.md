---
title: "sqitch-add-usage(3)"
name: "sqitch-add-usage"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sqitch-add-usage/"
description: "sqitch-add-usage – Sqitch add usage statement"
---

<p>sqitch-add-usage - Sqitch add usage statement</p> <h2>Usage</h2>
<pre>  sqitch add [options] [template options] &lt;change&gt; [&lt;target&gt;]
</pre> <h2>Options</h2>
<pre>    -c --change               name of the change to add
    -r --requires             require change
    -x --conflicts            declare conflicting change
    -a --all                  add change to all project plans
    -s --set                  set a template variable
    -n --note                 a note describing the change
    -t --template             name of the templates to use
       --template-directory   path to directory containing templates
       --use [template=path]  path to named template
       --with    [script]     create named script
       --without [script]     do not create named script
    -e --edit, --open-editor  open change scripts in an editor
    -f --plan-file  &lt;file&gt;    path to a deployment plan file
</pre>
