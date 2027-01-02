---
title: "sqitch-config-usage(3)"
name: "sqitch-config-usage"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sqitch-config-usage/"
description: "sqitch-config-usage – Sqitch config usage statement"
---

<p>sqitch-config-usage - Sqitch config usage statement</p> <h2>Usage</h2>
<pre>  sqitch [options] config [config options]
</pre> <h2>Options</h2>
<p>Config file location</p>

<pre>    --local               use local config file
    --user                use user config file
    --system              use system config file
    -f, --file &lt;file&gt;     use given config file
</pre>
<p>Action</p>

<pre>    --get                 get value: name [value-regex]
    --get-all             get all values: key [value-regex]
    --get-regexp          get values for regexp: name-regex [value-regex]
    --replace-all         replace all matching variables: name value [value_regex]
    --add                 adds a new variable: name value
    --unset               removes a variable: name [value-regex]
    --unset-all           removes all matches: name [value-regex]
    --rename-section      rename section: old-name new-name
    --remove-section      remove a section: name
    -l, --list            list all
    -e, --edit            opens an editor
</pre>
<p>Type</p>

<pre>    --bool                value is &quot;true&quot; or &quot;false&quot;
    --int                 value is decimal number
    --num                 value is decimal number
    --bool-or-int         value is --bool or --int
</pre>
