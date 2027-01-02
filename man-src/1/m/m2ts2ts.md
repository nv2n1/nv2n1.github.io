---
title: "m2ts2ts(1)"
name: "m2ts2ts"
section: "1"
letter: "m"
url: "/docs/linux/man/1-m2ts2ts/"
description: "m2ts2ts – convert .m2ts to .ts"
---

<p><code>m2ts2ts</code> – convert .m2ts to .ts</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>m2ts2ts</code></td> <td>[<code>-err stdout</code>] [<code>-err stderr</code>] [<code>-verbose</code> | <code>-v</code>] [<code>-quiet</code> | <code>-q</code>] [<code>-buffer</code> <var>buf_pkts</var> | <code>-b</code> <var>buf_pkts</var>] <var>in_file</var> | <code>-stdin</code> <var>out_file</var> | <code>-stdout</code></td> </tr>
</table><h2>DESCRIPTION</h2>
<p>Converts BDAV MPEG-2 Transport Stream file (M2TS) to an 'ordinary' TS file</p> <h3>Files</h3>
<dl> 
<dt><var>in_file</var></dt> 
<dd>is a BDAV MPEG-2 Transport Stream file (M2TS)(but see <code>-stdin</code> below).</dd> 
<dt><var>out_file</var></dt> 
<dd>is an H.222 Transport Stream file (but see <code>-stdout</code> below).</dd>
</dl> <h3>General switches</h3>
<dl> 
<dt><code>-err stdout</code></dt> 
<dd>Write error messages to standard output (the default)</dd> 
<dt><code>-err stderr</code></dt> 
<dd>Write error messages to standard error (Unix traditional)</dd> 
<dt><code>-v</code>, <code>-verbose</code></dt> 
<dd>Output extra information</dd> 
<dt><code>-q</code>, <code>-quiet</code></dt> 
<dd>Only output error messages</dd> 
<dt><code>-stdin</code></dt> 
<dd>Input from standard input instead of a file</dd> 
<dt><code>-stdout</code></dt> 
<dd>Output to standard output instead of a file. Forces <code>-quiet</code> and <code>-err stderr</code>.</dd> 
<dt><code>-b</code> <var>buf_pkts</var>, <code>-buffer</code> <var>buf_pkts</var></dt> 
<dd>Number of TS packets to buffer for reordering [default = 4]</dd>
</dl> <h2>SEE ALSO</h2>
<p>esdots(1),</p>
