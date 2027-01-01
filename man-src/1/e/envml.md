---
title: "envml(1)"
name: "envml"
section: "1"
letter: "e"
url: "/docs/linux/man/1-envml/"
description: "envml – run a command in an environment setting up by Modules"
---

<p>envml – run a command in an environment setting up by Modules</p> <h2>SYNOPSIS</h2>
<pre><code>envml [MODULE_ACTION]... [--] COMMAND [ARG]...</code></pre><h2>DESCRIPTION</h2>
<p>The <b>envml</b> command configures the environment using specified Environment Modules actions and then given command.</p>
<p>This is useful for running a command in a modified environment without permanently altering the current shell session.</p>
<p><b>envml</b> interprets its first arguments as module actions, then switches to command execution after either encountering <b>--</b> or determining that the remaining arguments form the actual command to run.</p> <h2>MODULE_ACTION FORMAT</h2>
<p>Each module action argument can be one of the following forms:</p> <ul> <li><b>purge</b> Unload all currently loaded modulefiles.</li> <li><b>restore[=coll]</b> Restore the module environment from the named collection <b>coll</b>. If no name is given, restores the default collection.</li> <li><b>unload=mod1[&amp;mod2...]</b> Unload one or more specified modulefiles.</li> <li><b>switch=mod1&amp;mod2</b> Unload <b>mod1</b> and load <b>mod2</b>.</li> <li><b>[load=]mod1[&amp;mod2...]</b> Load one or more specified modulefiles. <b>load=</b> can be omitted.</li>
</ul><p>Multiple MODULE_ACTIONs can be passed in a single argument using the colon (<b>:</b>) separator. The ampersand (<b>&amp;</b>) is used to specify multiple modules in a single action.</p> <h2>COMMAND EXECUTION</h2>
<p>Everything following the <b>--</b> separator is treated as the command to execute in the modified environment.</p>
<p>If no <b>--</b> separator is provided, <b>envml</b> assumes the first argument is a MODULE_ACTION and the remaining arguments form the command to execute.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>--help, -h</b></dt> 
<dd>Display usage information and exit.</dd>
</dl><h2>EXAMPLES</h2>
<p>Restore default module collection then run <b>command arg1 arg2</b>:</p> 
<pre>envml restore command arg1 arg2
</pre>
<p>Purge all modules, then load <b>mod1</b> and <b>mod2</b>, and run the command:</p> 
<pre>envml purge:mod1:mod2 command arg1 arg2
</pre>
<p>Use the <b>--</b> separator to avoid ambiguity:</p> 
<pre>envml restore load=mod1&amp;mod2 -- command arg1 arg2
</pre>
<h2>EXIT STATUS</h2>
<p>The <b>envml</b> command returns the exit status of the executed command or <b>1</b> if module action fails.</p> <h2>DIAGNOSTICS</h2>
<p>If the <b>module</b> command is not available in the shell (i.e., not a shell function), <b>envml</b> will print an error and exit.</p> <h2>SEE ALSO</h2>
<p><i>module</i>, <i>ml</i>, <i>modulefile</i></p> <h2>COPYRIGHT</h2>
<p>1996-2025, Modules Contributors</p>
