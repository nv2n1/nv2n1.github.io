---
title: "flappserver(1)"
name: "flappserver"
section: "1"
letter: "f"
url: "/docs/linux/man/1-flappserver/"
description: "flappserver – foolscap server"
---

<p>flappserver – foolscap server</p> <h2>SYNOPSIS</h2>
<pre><code>flappserver (create|add|list|start|stop)</code></pre><h2>DESCRIPTION</h2>
<p>This command controls a foolscap application server or 'flappserver'. It fulfills the same role as &quot;twistd&quot; does for Twisted code: allows sysadmins to configure and launch services without obligating them to write Python code for each one.</p>
<p>The options are described below.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>create</b></dt> 
<dd>Create a new app server.</dd> 
<dt><b>add</b></dt> 
<dd>Add new service to an app server.</dd> 
<dt><b>list</b></dt> 
<dd>List services in an app server.</dd> 
<dt><b>start</b></dt> 
<dd>Launch an app server.</dd> 
<dt><b>stop</b></dt> 
<dd>Shut down an app server.</dd> 
<dt><b>restart</b></dt> 
<dd>First stop, if necessary, then start a server.</dd> 
<dt><b>version</b></dt> 
<dd>Show the version.</dd> 
<dt><b>help</b></dt> 
<dd>Show the embedded help.</dd>
</dl> <h2>AUTHOR</h2>
<p><b>flappserver</b> is a tool that ships with foolscap, created by Brian Warner.</p>
<p>This manual page was written by Elliot Murphy &lt;elliot@ubuntu.com&gt;, for the Debian project (but may be used by others).</p>
