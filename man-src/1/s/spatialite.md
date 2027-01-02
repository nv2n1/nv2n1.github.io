---
title: "spatialite(1)"
name: "spatialite"
section: "1"
letter: "s"
url: "/docs/linux/man/1-spatialite/"
description: "spatialite – CLI backend for SpatiaLite"
---

<p>spatialite – CLI backend for SpatiaLite</p> <h2>SYNOPSIS</h2>
<pre><code>spatialite
[OPTIONS] FILENAME [SQL]</code></pre><h2>DESCRIPTION</h2>
<p><b>spatialite</b> is a CLI backend for SpatiaLite.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-bail</b></dt> 
<dd>stop after hitting an error</dd> 
<dt><b>-batch</b></dt> 
<dd>force batch I/O</dd> 
<dt><b>-column</b></dt> 
<dd>set output mode to 'column'</dd> 
<dt><b>-cmd</b> <i>command</i></dt> 
<dd>run <i>command</i> before reading stdin</dd> 
<dt><b>-csv</b></dt> 
<dd>set output mode to 'csv'</dd> 
<dt><b>-echo</b></dt> 
<dd>print commands before execution</dd> 
<dt><b>-init</b> <i>filename</i></dt> 
<dd>read/process named file</dd> 
<dt><b>-[no]header</b></dt> 
<dd>turn headers on or off</dd> 
<dt><b>-help</b></dt> 
<dd>show help message</dd> 
<dt><b>-html</b></dt> 
<dd>set output mode to HTML</dd> 
<dt><b>-interactive</b></dt> 
<dd>force interactive I/O</dd> 
<dt><b>-line</b></dt> 
<dd>set output mode to 'line'</dd> 
<dt><b>-list</b></dt> 
<dd>set output mode to 'list'</dd> 
<dt><b>-multiplex</b></dt> 
<dd>enable the multiplexor VFS (if support built in)</dd> 
<dt><b>-nullvalue</b> '<i>text</i>'</dt> 
<dd>set text string for NULL values</dd> 
<dt><b>-separator</b> '<i>x</i>'</dt> 
<dd>set output field separator (|)</dd> 
<dt><b>-stats</b></dt> 
<dd>print memory stats before each finalize</dd> 
<dt><b>-version</b></dt> 
<dd>show SQLite version</dd> 
<dt><b>-vfs</b> <i>NAME</i></dt> 
<dd>use NAME as the default VFS</dd> 
<dt><b>-vfstrace</b></dt> 
<dd>enable tracing of all VFS calls (if support built in)</dd>
</dl>
