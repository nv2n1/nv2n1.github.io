---
title: "cobra-cli-add(1)"
name: "cobra-cli-add"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cobra-cli-add/"
description: "cobra-cli-add – Add a command to a Cobra Application"
---

<p>cobra-cli-add – Add a command to a Cobra Application</p>
 <h2>SYNOPSIS</h2>
<pre><code>cobra add [COMMAND NAME] [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p>Add (cobra-cli add) will create a new command, with a license and the appropriate structure for a Cobra-based CLI application, and register it to its parent (default RootCmd).</p>
<p>If you want your command to be public, pass in the command name with an initial uppercase letter.</p>
<p>Example: cobra-cli add server -&gt; resulting in a new cmd/server.go</p>
 <h2>ALIASES</h2>
<p><b>add</b>, <b>command</b></p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>help for add</dd> 
<dt><b>-p</b>, <b>--parent</b> <i>string</i></dt> 
<dd>variable name of parent command for this command (default “rootCmd”)  </dd>
</dl> <h2>OPTIONS INHERITED FROM PARENT COMMAND</h2>
<dl> 
<dt><b>-a</b>, <b>--author</b> <i>string</i></dt> 
<dd>author name for copyright attribution (default “YOUR NAME”)</dd> 
<dt><b>--config</b> <i>string</i></dt> 
<dd>config file (default is $HOME/.cobra.yaml)</dd> 
<dt><b>-l</b>, <b>--license</b> <i>string</i></dt> 
<dd>name of license for the project</dd> 
<dt><b>--viper</b></dt> 
<dd>Use Viper for configuration  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b>cobra-cli(1)</b>, <b>cobra-cli-init(1)</b></p>
