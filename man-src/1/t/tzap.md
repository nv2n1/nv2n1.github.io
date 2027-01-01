---
title: "tzap(1)"
name: "tzap"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tzap/"
description: "tzap – a program to process channels.conf files."
---

<p>tzap – a program to process channels.conf files.</p> <h2>SYNOPSIS</h2>
<pre><code>tzap [options]&lt;channel_name&gt;</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>tzap</b> commands.</p>
<p><b>tzap</b> is a program to process channels.conf files.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-a number</b></dt> 
<dd>use given adapter (default 0)</dd> 
<dt><b>-f number</b></dt> 
<dd>use given frontend (default 0)</dd> 
<dt><b>-d number</b></dt> 
<dd>use given demux (default 0)</dd> 
<dt><b>-c file</b></dt> 
<dd>read channels list from 'file'</dd> 
<dt><b>-x</b></dt> 
<dd>exit after tuning</dd> 
<dt><b>-H</b></dt> 
<dd>human readable output</dd> 
<dt><b>-r</b></dt> 
<dd>set up /dev/dvb/adapterX/dvr0 for TS recording</dd> 
<dt><b>-s</b></dt> 
<dd>only print summary</dd> 
<dt><b>-S</b></dt> 
<dd>run silently (no output)</dd> 
<dt><b>-F</b></dt> 
<dd>set up frontend only, don't touch demux</dd> 
<dt><b>-t number</b></dt> 
<dd>timeout (seconds)</dd> 
<dt><b>-o file</b></dt> 
<dd>output filename (use -o - for stdout)</dd> 
<dt><b>-h</b></dt> 
<dd>display this help and exit</dd>
</dl>
<p>This manual page was written by Uwe Bugla &lt;uwe.bugla@gmx.de&gt;.</p>
