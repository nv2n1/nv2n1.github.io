---
title: "azap(1)"
name: "azap"
section: "1"
letter: "a"
url: "/docs/linux/man/1-azap/"
description: "azap – a program to process channels.conf files."
---

<p>azap – a program to process channels.conf files.</p> <h2>SYNOPSIS</h2>
<pre><code>azap [options]&lt;channelname&gt;</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>azap</b> commands.</p>
<p><b>azap</b> is a program to process a channels.conf file.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-a adapter_num</b></dt> 
<dd>use given adapter (default 0)</dd> 
<dt><b>-f frontend_id</b></dt> 
<dd>use given frontend (default 0)</dd> 
<dt><b>-d demux_id</b></dt> 
<dd>use given demux (default 0)</dd> 
<dt><b>-c conf_file</b></dt> 
<dd>read channels list from 'file'</dd> 
<dt><b>-r</b></dt> 
<dd>set up /dev/dvb/adapterX/dvr0 for TS recording</dd> 
<dt><b>-h</b></dt> 
<dd>print this help text</dd>
</dl>
<p>This manual page was written by Uwe Bugla &lt;uwe.bugla@gmx.de&gt;.</p>
