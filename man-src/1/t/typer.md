---
title: "typer(1)"
name: "typer"
section: "1"
letter: "t"
url: "/docs/linux/man/1-typer/"
description: "typer – run Typer scripts with completion, without having to create a package"
---

<p><b>typer</b> – run Typer scripts with completion, without having to create a package</p> <h2>SYNOPSIS</h2>
<pre><code>typer [OPTIONS] [PATH_OR_MODULE] COMMAND [ARGS]...</code></pre><h2>OPTIONS</h2> <h3>ARGUMENTS</h3>
<dl> 
<dt><i>PATH_OR_MODULE</i></dt> 
<dd>Python3 script that typer will run as a CLI application.</dd>
</dl> <h3>OPTIONS</h3>
<dl> 
<dt><b>--app <i> TEXT</i></b></dt> 
<dd>The typer app object/variable to use.</dd> 
<dt><b>--func <i> TEXT</i></b></dt> 
<dd>The function to convert to Typer.</dd> 
<dt><b>--version</b></dt> 
<dd>Print version and exit.</dd> 
<dt><b>--install-completion [bash|zsh|fish|powershell|pwsh]</b></dt> 
<dd>Install completion for the current shell.</dd> 
<dt><b>--show-completion [bash|zsh|fish|powershell|pwsh]</b></dt> 
<dd>Show completion for the current shell, to copy it or customize the installation.</dd> 
<dt><b>--help</b></dt> 
<dd>Show a help message and exit.</dd>
</dl> <h3>COMMANDS</h3>
<dl> 
<dt><b>utils</b></dt> 
<dd>Extra utility commands for Typer apps.</dd>
<dd>See <b>typer-utils</b>(1).</dd></dl> <h2>SEE ALSO</h2>
<p><b>typer-utils</b>(1)</p>
