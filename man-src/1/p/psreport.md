---
title: "psreport(1)"
name: "psreport"
section: "1"
letter: "p"
url: "/docs/linux/man/1-psreport/"
description: "psreport – Report on the contents of a PS"
---

<p><code>psreport</code> – Report on the contents of a PS</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>psreport</code></td> <td>[<code>-err stdout</code>] [<code>-err stderr</code>] [<code>-verbose</code> | <code>-v</code>] [<code>-max</code> <var>max_pkts</var> | <code>-m</code> <var>max_pkts</var>] [<code>-dvd</code> | <code>-notdvd</code> | <code>-nodvd</code>] <var>in_file</var> | <code>-stdin</code></td> </tr>
</table><h2>DESCRIPTION</h2>
<p>Report on the packets in a Program Stream.</p> <h3>Files</h3>
<dl> 
<dt><var>in_file</var></dt> 
<dd>is an H.222 Program Stream file (but see <code>-stdin</code> below)</dd>
</dl> <h3>Switches</h3>
<dl> 
<dt><code>-err stdout</code></dt> 
<dd>Write error messages to standard output (the default)</dd> 
<dt><code>-err stderr</code></dt> 
<dd>Write error messages to standard error (Unix traditional)</dd> 
<dt><code>-stdin</code></dt> 
<dd>Input from standard input, instead of a file</dd> 
<dt><code>-v</code>, <code>-verbose</code></dt> 
<dd>Output packet data as well</dd> 
<dt><code>-stdin</code></dt> 
<dd>Take input from &lt;stdin&gt;, instead of a named file</dd> 
<dt><code>-max</code> <var>max_pkts</var>, <code>-m</code> <var>max_pkts</var></dt> 
<dd>Maximum number of PS packets to read</dd> 
<dt><code>-dvd</code></dt> 
<dd>The PS data is from a DVD. This is the default. This switch has no effect on MPEG-1 PS data.</dd> 
<dt><code>-notdvd</code>, <code>-nodvd</code></dt> 
<dd>The PS data is not from a DVD. The DVD specification stores AC-3 (Dolby), DTS and other audio in a specialised manner in private_stream_1.</dd>
</dl> <h2>SEE ALSO</h2>
<p>esdots(1),</p>
