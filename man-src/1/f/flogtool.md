---
title: "flogtool(1)"
name: "flogtool"
section: "1"
letter: "f"
url: "/docs/linux/man/1-flogtool/"
description: "flogtool – foolscap log tool"
---

<p><b>flogtool - foolscap log tool</b></p> <h2>SYNOPSIS</h2>
<pre><code>flogtool (tail|create-gatherer|dump|filter|web-viewer)</code></pre><h2>DESCRIPTION</h2>
<p>flogtool is an interface to the logging capabilities in the <b>python-foolscap</b> package.</p>
<p>The available options are described below.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>tail</b></dt> 
<dd>follow logs of the target node</dd> 
<dt><b>create-gatherer</b></dt> 
<dd>Make a .tac file which will record all logs to a given directory.</dd> 
<dt><b>create-incident-gatherer</b></dt> 
<dd>Make a .tac file which will record all incidents to a given directory</dd> 
<dt><b>dump</b></dt> 
<dd>Dump the logs recorded by 'flogtool gather'.</dd> 
<dt><b>filter</b></dt> 
<dd>Produce a new file with a subset of the events from another file.</dd> 
<dt><b>web-viewer</b></dt> 
<dd>View the logs through a web page.</dd>
</dl> <h2>AUTHOR</h2>
<p><b>flogtool</b> is a tool that ships with foolscap, created by Brian Warner.</p>
<p>This manual page was written by Stephan Peijnik &lt;debian@sp.or.at&gt;, for the Debian project (but may be used by others).</p>
