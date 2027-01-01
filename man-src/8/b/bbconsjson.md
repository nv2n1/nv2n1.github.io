---
title: "bbconsjson(8)"
name: "bbconsjson"
section: "8"
letter: "b"
url: "/docs/linux/man/8-bbconsjson/"
description: "bbconsjson – Bacula's JSON configuration export tool"
---

<p> bbconsjson – Bacula's JSON configuration export tool</p> <h2>SYNOPSIS</h2>
<pre><code>bbconsjson [options]</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>bbconsjson</b> command. <br/> This is a simple program that will allow you to dump the Bacula Console configuration in JSON format.</p> <h2>OPTIONS</h2>
<p>A summary of options is included below.</p>
<dl> 
<dt><b>-?</b></dt> 
<dd>Show version and usage of program.</dd> 
<dt><b>-d </b><i>nn</i></dt> 
<dd>Set debug level to <i>nn</i>.</dd> 
<dt><b>-dt</b></dt> 
<dd>Print timestamp in debug output</dd> 
<dt><b>-r &lt;res&gt;</b></dt> 
<dd>Get resource type</dd> 
<dt><b>-n &lt;name&gt;</b></dt> 
<dd>Get resource name</dd> 
<dt><b>-l &lt;dirs&gt;</b></dt> 
<dd>Get only directives matching dirs (use with -r)</dd> 
<dt><b>-D</b></dt> 
<dd>Get only data</dd> 
<dt><b>-R</b></dt> 
<dd>Do not apply JobDefs to Job</dd> 
<dt><b>-c &lt;file&gt;</b></dt> 
<dd>Set configuration file to file</dd> 
<dt><b>-d &lt;nn&gt;</b></dt> 
<dd>Set debug level to &lt;nn&gt;</dd> 
<dt><b>-dt</b></dt> 
<dd>Print timestamp in debug output</dd> 
<dt><b>-t</b></dt> 
<dd>Read configuration and exit</dd> 
<dt><b>-s</b></dt> 
<dd>Output in show text format</dd> 
<dt><b>-v</b></dt> 
<dd>Verbose user messages</dd>
</dl> <h2>AUTHOR</h2>
<p>This manual page was written by Eric Bollengier &lt;eric@baculasystems.com&gt;. This man page document is released under the BSD 2-Clause license.</p>
