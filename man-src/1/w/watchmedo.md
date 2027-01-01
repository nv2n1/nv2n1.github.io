---
title: "watchmedo(1)"
name: "watchmedo"
section: "1"
letter: "w"
url: "/docs/linux/man/1-watchmedo/"
description: "watchmedo – monitor file system events"
---

<p>watchmedo – monitor file system events</p> <h2>SYNOPSIS</h2>
<pre><code>watchmedo task [options]...
watchmedo [option]</code></pre><h2>DESCRIPTION</h2>
<p>This manual page briefly documents the <b>watchmedo</b> command.</p>
<p><b>watchmedo</b> is a program that monitors for file system events. It is run with a <i>task</i> specified, which is one of the following:</p>
<dl> 
<dt><b>tricks-from</b></dt> 
<dd>Command to execute tricks from a tricks configuration file.</dd> 
<dt><b>tricks</b></dt> 
<dd>A synonym for <b>tricks-from</b>.</dd> 
<dt><b>tricks-generate-yaml</b></dt> 
<dd>Command to generate Yaml configuration for tricks named on the command line.</dd> 
<dt><b>generate-tricks-yaml</b></dt> 
<dd>A synonym for <b>tricks-generate-yaml</b>.</dd> 
<dt><b>log</b></dt> 
<dd>Command to log file system events to the console.</dd> 
<dt><b>shell-command</b></dt> 
<dd>Command to execute shell commands in response to file system events.</dd> 
<dt><b>auto-restart</b></dt> 
<dd>Command to start a long-running subprocess and restart it on matched events.</dd>
</dl> <h2>OPTIONS</h2>
<p>Each of these has a number of options and required parameters. More details can be found by running <b>watchmedo</b> <i>task</i> <b>-h</b>.</p>
<p>These programs also provide the usual GNU command line options:</p>
<dl> 
<dt><b>-h, --help</b></dt> 
<dd>Show summary of options.</dd> 
<dt><b>--version</b></dt> 
<dd>Show version of program.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>watchdog</b>(3). <br/> There is a little more information in the README file, available on Debian systems as /usr/share/doc/python3-watchdog/README.rst.gz.</p>
