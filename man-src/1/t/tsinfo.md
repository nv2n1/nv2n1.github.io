---
title: "tsinfo(1)"
name: "tsinfo"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tsinfo/"
description: "tsinfo – get info about the contents of a transport stream"
---

<p><code>tsinfo</code> – get info about the contents of a transport stream</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>tsinfo</code></td> <td>[<code>-err stdout</code>] [<code>-err stderr</code>] [<code>-stdin</code>] [<code>-verbose</code> | <code>-v</code>] [<code>-max</code> <var>max_scan</var> | <code>-m</code> <var>max_scan</var>] [<code>-repeat</code> <var>PMT_count</var>] [<var>file</var>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p>Report on the program streams in a Transport Stream. This command just dumps the initial PAT/PMT pairing. If you want more info on the program streams within the transport stream then use tsreport(1).</p>
<dl> 
<dt><code>-err stdout</code></dt> 
<dd>Write error messages to standard output (the default)</dd> 
<dt><code>-err stderr</code></dt> 
<dd>Write error messages to standard error (Unix traditional)</dd> 
<dt><code>-stdin</code></dt> 
<dd>Input from standard input, instead of a file</dd> 
<dt><code>-v</code>, <code>-verbose</code></dt> 
<dd>Output extra information about packets</dd> 
<dt><code>-m</code> <var>max_scan</var>, <code>-max</code> <var>max_scan</var></dt> 
<dd><var>max_qscan</var> is the Number of TS packets to scan. Defaults to 10000.</dd> 
<dt><code>-repeat</code> <var>PMT_count</var></dt> 
<dd>Look for <var>PMT_count</var> PMT packets, and report on each</dd> 
<dt><var>file</var></dt> 
<dd>The transport stream file to get info on. If <code>-stdin</code> is specified then no <var>file</var> is expected</dd>
</dl> <h2>SEE ALSO</h2>
<p>tsreport(1)</p>
