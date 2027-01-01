---
title: "zap(1)"
name: "zap"
section: "1"
letter: "z"
url: "/docs/linux/man/1-zap/"
description: "zap – a program to process channels.conf files."
---

<p>zap – a program to process channels.conf files.</p> <h2>SYNOPSIS</h2>
<pre><code>zap [options]&lt;channelname&gt;</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>zap</b> commands.</p>
<p><b>zap</b> is a program to process a channels.conf file.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-adapter &lt;id&gt;</b></dt> 
<dd>adapter to use (default 0)</dd> 
<dt><b>-frontend &lt;id&gt;</b></dt> 
<dd>frontend to use (default 0)</dd> 
<dt><b>-demux &lt;id&gt;</b></dt> 
<dd>demux to use (default 0)</dd> 
<dt><b>-caslotnum &lt;id&gt;</b></dt> 
<dd>ca slot number to use (default 0)</dd> 
<dt><b>-channels &lt;filename&gt;</b></dt> 
<dd>channels.conf file</dd> 
<dt><b>-secfile &lt;filename&gt;</b></dt> 
<dd>Optional sec.conf file</dd> 
<dt><b>-secid &lt;secid&gt;</b></dt> 
<dd>ID of the SEC configuration to use</dd> 
<dt><b>-nomoveca</b></dt> 
<dd>Do not attempt to move CA descriptors from stream to program level</dd> 
<dt><b>-h</b></dt> 
<dd>print this help text</dd>
</dl>
<p>This manual page was written by Uwe Bugla &lt;uwe.bugla@gmx.de&gt;.</p>
