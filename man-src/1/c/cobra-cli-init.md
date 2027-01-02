---
title: "cobra-cli-init(1)"
name: "cobra-cli-init"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cobra-cli-init/"
description: "cobra-cli-init – Initialize a Cobra Application"
---

<p>cobra-cli-init – Initialize a Cobra Application</p>
 <h2>SYNOPSIS</h2>
<pre><code>cobra-cli init [PATH] [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p>Initialize (cobra-cli init) will create a new application, with a license and the appropriate structure for a Cobra-based CLI application.</p>
<p>cobra-cli init must be run inside of a Go module (please run “go mod init &lt;MODNAME&gt;” first)</p>
 <h2>ALIASES</h2>
<p><b>init</b>, <b>initialize</b>, <b>initialise</b>, <b>create</b></p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>help for init  </dd>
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
<p><b>cobra-cli(1)</b>, <b>cobra-cli-add(1)</b></p>
