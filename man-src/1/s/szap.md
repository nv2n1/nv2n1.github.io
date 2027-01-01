---
title: "szap(1)"
name: "szap"
section: "1"
letter: "s"
url: "/docs/linux/man/1-szap/"
description: "szap – a program to process channels.conf files."
---

<p>szap – a program to process channels.conf files.</p> <h2>SYNOPSIS</h2>
<pre><code>szap [options]</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>szap</b> commands.</p>
<p><b>szap</b> is a program to process a channels.conf file.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-n channel-number | channel_name</b></dt> 
<dd>zap to channel via number or full name (case insensitive)</dd> 
<dt><b>-q</b></dt> 
<dd>list known channels</dd> 
<dt><b>-a number</b></dt> 
<dd>use given adapter (default 0)</dd> 
<dt><b>-f number</b></dt> 
<dd>use given frontend (default 0)</dd> 
<dt><b>-d number</b></dt> 
<dd>use given demux (default 0)</dd> 
<dt><b>-c file</b></dt> 
<dd>read channels list from 'file'</dd> 
<dt><b>-b</b></dt> 
<dd>enable Audio Bypass (default no)</dd> 
<dt><b>-x</b></dt> 
<dd>exit after tuning</dd> 
<dt><b>-H</b></dt> 
<dd>human readable output</dd> 
<dt><b>-r</b></dt> 
<dd>set up /dev/dvb/adapterX/dvr0 for TS recording</dd> 
<dt><b>-l lnb-type (DVB-S Only) (use -l help to print types) or</b></dt> 
 
<dt><b>-l low[,high[,switch]] in Mhz</b></dt> 
 
<dt><b>-i</b></dt> 
<dd>run interactively, allowing you to type in channel names</dd> 
<dt><b>-p</b></dt> 
<dd>add pat and pmt to TS recording (implies -r) or -n numbers for zapping</dd>
</dl>
<p>This manual page was written by Uwe Bugla &lt;uwe.bugla@gmx.de&gt;.</p>
