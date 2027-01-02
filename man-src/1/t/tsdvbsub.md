---
title: "tsdvbsub(1)"
name: "tsdvbsub"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tsdvbsub/"
description: "tsdvbsub – Dump DVB subtitling from a stream"
---

<p><code>tsdvbsub</code> – Dump DVB subtitling from a stream</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>tsdvbsub</code></td> <td>[<code>-err stdout</code>] [<code>-err stderr</code>] [<code>-verbose</code> | <code>-v</code>] [<code>-quiet</code> | <code>-q</code>] [<code>-max</code> <var>max_pkts</var> | <code>-m</code> <var>max_pkts</var>] [<code>-pid</code> <var>pid_no</var>] [<code>-prog</code> <var>prog_no</var>] <var>in_file</var> | <code>-stdin</code></td> </tr>
</table><h2>DESCRIPTION</h2>
<p>Parse &amp; dump the contents of a single DVB subtitling stream from a Transport Stream (or Program Stream).</p> <h3>Files</h3>
<dl> 
<dt><var>in_file</var></dt> 
<dd>is an H.222 Transport Stream file (but see <code>-stdin</code> and <code>-pes</code> below).</dd>
</dl> <h3>Stream to extract</h3>
<dl> 
<dt><code>-pid</code> <var>pid_no</var></dt> 
<dd>Output data for the stream with the given <var>pid_no</var>. Use -pid 0x&lt;pid&gt; to specify a hex value [default = the stream will be located from the PMT info]</dd> 
<dt><code>-prog</code> <var>prog_no</var></dt> 
<dd>Program number [default = 1]</dd>
</dl> <h3>general switches</h3>
<dl> 
<dt><code>-err stdout</code></dt> 
<dd>Write error messages to standard output (the default)</dd> 
<dt><code>-err stderr</code></dt> 
<dd>Write error messages to standard error (Unix traditional)</dd> 
<dt><code>-v</code>, <code>-verbose</code></dt> 
<dd>Output informational/diagnostic messages</dd> 
<dt><code>-q</code>, <code>-quiet</code></dt> 
<dd>Only output error messages</dd> 
<dt><code>-stdin</code></dt> 
<dd>Input from standard input, instead of a file</dd> 
<dt><code>-m</code> <var>max_pkts</var>, <code>-max</code> <var>max_pkts</var></dt> 
<dd>Maximum number of TS packets to read</dd>
</dl> <h2>SEE ALSO</h2>
<p>esdots(1),</p>
