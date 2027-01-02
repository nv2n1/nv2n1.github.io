---
title: "ts_packet_insert(1)"
name: "ts_packet_insert"
section: "1"
letter: "t"
url: "/docs/linux/man/1-ts_packet_insert/"
description: "ts_packet_insert – Insert TS packets into a Transport Stream"
---

<p><code>ts_packet_insert</code> – Insert TS packets into a Transport Stream</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>ts_packet_insert</code></td> <td>[<code>-err stdout</code>] [<code>-err stderr</code>] [<code>-p</code> <var>positions</var>] [<code>-pid</code> <var>pid_no</var>] [<code>-s</code> <code>-string</code>] [<code>-o</code> <var>out_file</var>] <var>in_file</var></td> </tr>
</table><h2>DESCRIPTION</h2>
<p>Insert TS packets into a Transport Stream at positions specified by the user.</p> <h3>Input</h3>
<dl> 
<dt><var>in_file</var></dt> 
<dd>An H.222 Transport Stream file.</dd>
</dl> <h3>Switches</h3>
<dl> 
<dt><code>-err stdout</code></dt> 
<dd>Write error messages to standard output (the default)</dd> 
<dt><code>-err stderr</code></dt> 
<dd>Write error messages to standard error (Unix traditional)</dd> 
<dt><code>-p</code> <var>positions</var></dt> 
<dd>This a a colon (':') delimited string of numbers between 0 and 1, representing how far through to put each TS packet. E.g., -p 0.1:0.4:0.7:0.9 will insert 4 packets at 10%, 40%, 70% and 90% through the file.</dd> 
<dt><code>-pid</code> <var>pid_no</var></dt> 
<dd>The inserted packets will have the PID specified. [default = 0x68]</dd> 
<dt><code>-s</code> <var>string</var></dt> 
<dd>The inserted packets will contain <var>string</var> as their payload. [default = 'Inserted packet']</dd> 
<dt><code>-o</code> <var>out_file</var></dt> 
<dd>The new TS file will be written out with the given name [default = out.ts]</dd>
</dl> <h2>EXAMPLES</h2>
<p>ts_packet_insert -p 0.3:0.6 -o out.ts -pid 89 -s &quot;AD=start&quot; in.ts</p> <h2>SEE ALSO</h2>
<p>esdots(1),</p>
