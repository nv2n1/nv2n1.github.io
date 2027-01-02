---
title: "kitten-run-shell(1)"
name: "kitten-run-shell"
section: "1"
letter: "k"
url: "/docs/linux/man/1-kitten-run-shell/"
description: "kitten-run-shell – Run the user's shell with shell integration enabled"
---

<p>kitten-run-shell - Run the user's shell with shell integration enabled</p> <h2>Usage</h2>
<table> <tr> <td><code>kitten run-shell [options] [optional cmd to run before running the shell ...]</code></td> <td></td> </tr>
</table> <h2>Description</h2>
<p>Run the users's configured shell. If the shell supports shell integration, enable it based on the user's configured shell_integration setting.</p> <h2>Options</h2>
<dl> 
<dt><b>--shell-integration</b></dt> 
<dd>Specify a value for the <b>shell_integration option, overriding the one from</b> <i>kitty.conf.</i></dd> 
<dt><b>--shell</b><i> [=.]</i></dt> 
<dd>Specify the shell command to run. The default value of . will use the parent shell if recognized, falling back to the value of the <b>shell option from</b> <i>kitty.conf.</i></dd> 
<dt><b>--env</b></dt> 
<dd>Specify an env var to set before running the shell. Of the form KEY=VAL. Can be specified multiple times. If no = is present KEY is unset.</dd> 
<dt><b>--cwd</b></dt> 
<dd>The working directory to use when executing the shell.</dd> 
<dt><b>--inject-self-onto-path</b><i> [=always]</i></dt> 
<dd>Add the directory containing this kitten binary to PATH. Directory is added only if not already present. <p>Choices: always, never, unless-root</p> </dd> 
<dt><b>--help, -h</b><i> [=no]</i></dt> 
<dd>Show help for this command</dd>
</dl>
