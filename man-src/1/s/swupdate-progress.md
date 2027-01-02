---
title: "swupdate-progress(1)"
name: "swupdate-progress"
section: "1"
letter: "s"
url: "/docs/linux/man/1-swupdate-progress/"
description: "progress – SWUpdate progress tool"
---

<p>progress – SWUpdate progress tool</p>
<p>swupdate-progress tries to connect to a running instance of SWUpdate to get the status of a running update.</p> <h2>SYNOPSIS</h2>
<pre><code>swupdate-progress [option]</code></pre><h2>DESCRIPTION</h2>
<p>swupdate-progress is an example how to connect to SWUpdate via the progress interface. It shows on stdout a simple bar with the percent indication of the current update and reports the result of the update. It can optionally drive &quot;psplash&quot; or execute a script after an update.</p> <dl> 
<dt><b>-c</b></dt> 
<dd>Use colors to show results on stdout</dd> 
<dt><b>-e</b></dt> 
<dd>Command to be execute after an update</dd> 
<dt><b>-p</b></dt> 
<dd>send percentage to psplash</dd> 
<dt><b>-r</b></dt> 
<dd>optionally reboot the target after a successful update</dd> 
<dt><b>-s</b></dt> 
<dd>path to progress IPC socket in case the default is not taken</dd> 
<dt><b>-w</b></dt> 
<dd>waits for a SWUpdate connection instead of exit with error</dd> 
<dt><b>-q</b></dt> 
<dd>don't print progress bar</dd> 
<dt><b>-h</b></dt> 
<dd>print a help</dd>
</dl><h2>Copyright</h2>
<p>2013-2026, Stefano Babic</p>
