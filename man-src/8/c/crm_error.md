---
title: "crm_error(8)"
name: "crm_error"
section: "8"
letter: "c"
url: "/docs/linux/man/8-crm_error/"
description: "Pacemaker – Part of the Pacemaker cluster resource manager"
---

<p>Pacemaker – Part of the Pacemaker cluster resource manager</p> <h2>SYNOPSIS</h2>
<pre><code>crm_error [options] -- &lt;rc&gt; [...]</code></pre><h2>DESCRIPTION</h2>
<p>crm_error - display name or description of a Pacemaker error code</p> <h2>OPTIONS</h2> <h3>Help Options:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Show help options</dd> 
<dt><b>--help-all</b></dt> 
<dd>Show all help options</dd> 
<dt><b>--help-output</b></dt> 
<dd>Show output help</dd>
</dl> <h3>Output Options:</h3>
<dl> 
<dt><b>--output-as</b>=<i>FORMAT</i></dt> 
<dd>Specify output format as one of: text (default), xml</dd> 
<dt><b>--output-to</b>=<i>DEST</i></dt> 
<dd>Specify file name for output (or &quot;-&quot; for stdout)</dd>
</dl> <h3>Application Options:</h3>
<dl> 
<dt>-$, <b>--version</b></dt> 
<dd>Display software version and exit</dd> 
<dt><b>-V</b>, <b>--verbose</b></dt> 
<dd>Increase debug output (may be specified multiple times)</dd> 
<dt><b>-n</b>, <b>--name</b></dt> 
<dd>Show error's name with its description (useful for looking for sources of the error in source code)</dd> 
<dt><b>-l</b>, <b>--list</b></dt> 
<dd>Show all known errors (enabled by default if no rc is specified)</dd> 
<dt><b>-X</b>, <b>--exit</b></dt> 
<dd>Interpret as exit code rather than legacy function return value</dd> 
<dt><b>-r</b>, <b>--rc</b></dt> 
<dd>Interpret as return code rather than legacy function return value</dd>
</dl> <h2>AUTHOR</h2>
<p>Written by Andrew Beekhof and the Pacemaker project contributors</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to https://bugs.clusterlabs.org/enter_bug.cgi?product=Pacemaker</p>
