---
title: "ts2es(1)"
name: "ts2es"
section: "1"
letter: "t"
url: "/docs/linux/man/1-ts2es/"
description: "ts2es – Extract a program stream from a Transport Stream"
---

<p><code>ts2es</code> – Extract a program stream from a Transport Stream</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>ts2es</code></td> <td><code>-pid</code> <var>pid</var> | <code>-video</code> | <code>-audio</code> [<code>-err stdout</code>] [<code>-err stderr</code>] [<code>-verbose</code> | <code>-v</code>] [<code>-quiet</code> | <code>-q</code>] [<code>-max</code> <var>max_pkts</var> | <code>-m</code> <var>max_pkts</var>] [<code>-pes</code> | <code>-ps</code>] <var>in_file</var> | <code>-stdin</code> <var>out_file</var> | <code>-stdout</code></td> </tr>
</table><h2>DESCRIPTION</h2>
<p>Extract a single (elementary) program stream from a Transport Stream (or Program Stream).</p> <h3>Files</h3>
<dl> 
<dt><var>in_file</var></dt> 
<dd>is an H.222 Transport Stream file (but see -stdin and -pes)</dd> 
<dt><var>out_file</var></dt> 
<dd>is a single elementary stream file (but see -stdout)</dd>
</dl> <h3>Which stream to extract:</h3>
<dl> 
<dt><code>-pid</code> <var>pid</var></dt> 
<dd>Output data for the stream with the given <var>pid</var>. Use <code>-pid</code> 0x<var>pid</var> to specify a hex value</dd> 
<dt><code>-video</code></dt> 
<dd>Output data for the (first) video stream named in the (first) PMT. This is the default.</dd> 
<dt><code>-audio</code></dt> 
<dd>Output data for the (first) audio stream named in the (first) PMT</dd>
</dl> <h3>Switches</h3>
<dl> 
<dt><code>-err stdout</code></dt> 
<dd>Write error messages to standard output (the default)</dd> 
<dt><code>-err stderr</code></dt> 
<dd>Write error messages to standard error (Unix traditional)</dd> 
<dt><code>-stdin</code></dt> 
<dd>Input from standard input, instead of a file</dd> 
<dt><code>-v</code>, <code>-verbose</code></dt> 
<dd>Output extra information about packets</dd> 
<dt><code>-q</code>, <code>-quiet</code></dt> 
<dd>Only output error messages</dd> 
<dt><code>-max</code> <var>max_pkts</var>, <code>-m</code> <var>max_pkts</var></dt> 
<dd>Maximum number of TS packets to read.</dd> 
<dt><code>-pes</code>, <code>-ps</code></dt> 
<dd>Use the PES interface to read ES units from the input file. This allows PS data to be read (there is no point in using this for TS data). Does not support <code>-pid</code>, <code>-stdin</code> or <code>-stdout.</code></dd>
</dl> <h2>SEE ALSO</h2>
<p>esdots(1),</p>
