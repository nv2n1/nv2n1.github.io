---
title: "czap(1)"
name: "czap"
section: "1"
letter: "c"
url: "/docs/linux/man/1-czap/"
description: "czap – a program to process channels.conf files."
---

<p>czap – a program to process channels.conf files.</p> <h2>SYNOPSIS</h2>
<pre><code>czap [options]&lt;channelname&gt;</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>czap</b> commands.</p>
<p><b>czap</b> is a program to process a channels.conf file.</p> <h2>OPTIONS &lt;channel name&gt;</h2>
<dl> 
<dt><b>-a adapter_num</b></dt> 
<dd>use given adapter (default 0)</dd> 
<dt><b>-f frontend_id</b></dt> 
<dd>use given frontend (default 0)</dd> 
<dt><b>-d demux_id</b></dt> 
<dd>use given demux (default 0)</dd> 
<dt><b>-c conf_file</b></dt> 
<dd>read channels list from 'file'</dd> 
<dt><b>-H</b></dt> 
<dd>produce human readable output</dd> 
<dt><b>-n channel_num</b></dt> 
<dd>use given channel number</dd> 
<dt><b>-x</b></dt> 
<dd>exit after tuning</dd> 
<dt><b>-c conf_file -l</b></dt> 
<dd>list channel names in channels.conf file <b>-r</b> set up /dev/dvb/adapterX/dvr0 for TS recording</dd> 
<dt><b>-h</b></dt> 
<dd>print this help text</dd>
</dl>
<p>This manual page was written by Uwe Bugla &lt;uwe.bugla@gmx.de&gt;.</p>
