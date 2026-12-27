---
title: "git-mergetool--lib(1)"
name: "git-mergetool--lib"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-mergetool--lib/"
description: "git-mergetool--lib – Common Git merge tool shell scriptlets"
---

<p>git-mergetool--lib – Common Git merge tool shell scriptlets</p> <h2>SYNOPSIS</h2>
<pre><code>TOOL_MODE=(diff|merge) . "$(git --exec-path)/git-mergetool--lib"</code></pre><h2>DESCRIPTION</h2>
<p>This is not a command the end user would want to run. Ever. This documentation is meant for people who are studying the Porcelain-ish scripts and/or are writing new ones.</p>
<p>The <i>git-mergetool--lib</i> scriptlet is designed to be sourced (using .) by other shell scripts to set up functions for working with Git merge tools.</p>
<p>Before sourcing <i>git-mergetool--lib</i>, your script must set <b>TOOL_MODE</b> to define the operation mode for the functions listed below. <i>diff</i> and <i>merge</i> are valid values.</p> <h2>FUNCTIONS</h2>
<p>get_merge_tool</p>
<p>Returns a merge tool. The return code is 1 if we returned a guessed merge tool, else 0. <i>$GIT_MERGETOOL_GUI</i> may be set to <i>true</i> to search for the appropriate guitool.</p>
<p>get_merge_tool_cmd</p>
<p>Returns the custom command for a merge tool.</p>
<p>get_merge_tool_path</p>
<p>Returns the custom path for a merge tool.</p>
<p>initialize_merge_tool</p>
<p>Brings merge tool specific functions into scope so they can be used or overridden.</p>
<p>run_merge_tool</p>
<p>Launches a merge tool given the tool name and a true/false flag to indicate whether a merge base is present. <i>$MERGED</i>, <i>$LOCAL</i>, <i>$REMOTE</i>, and <i>$BASE</i> must be defined for use by the merge tool.</p> <h2>GIT</h2>
<p>Part of the <b><a href="/docs/linux/man/1-git/">git</a></b>(1) suite</p>
