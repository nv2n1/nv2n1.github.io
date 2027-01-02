---
title: "tsplay(1)"
name: "tsplay"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tsplay/"
description: "tsplay – stream a file"
---

<p><code>tsplay</code> – stream a file</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>tsplay</code></td> <td><code>-help</code> [<var>subject</var>]</td> </tr>
</table><table> <tr> <td><code>tsplay</code></td> <td>[<code>-details</code>] [<code>-err stdout</code>] [<code>-err stderr</code>] [<code>-quiet</code> | <code>-q</code>] [<code>-verbose</code> | <code>-v</code>] [<code>-loop</code>] [<code>-max</code> <var>max_pkts</var> | <code>-m</code> <var>max_pkts</var>] [<code>-mcastif</code> <var>mcast_if</var> | <code>-i</code> <var>mcast_if</var>] [<code>-tcp</code> | <code>-udp</code>] <var>in_file</var> | <code>-stdin</code> <var>host</var>[:<var>port</var>] | <code>-output</code> <var>out_file</var> | <code>-o</code> <var>out_file</var> | <code>-stdout</code></td> </tr>
</table><h2>DESCRIPTION</h2>
<p>Act as a server which plays the given file (containing Transport Stream or Program Stream data). The output is always Transport Stream.</p> <h3>Input</h3>
<dl> 
<dt><var>in_file</var></dt> 
<dd>Input is from the named H.222 TS file.</dd> 
<dt><code>-stdin</code></dt> 
<dd>Input is from standard input.</dd>
</dl> <h3>Output</h3>
<dl> 
<dt><var>host</var>[:<var>port</var>]</dt> 
<dd>Normally, output is to a named host. If <var>port</var> is not specified, it defaults to 88. Output defaults to UDP.</dd> 
<dt><code>-o</code> <var>out_file</var>, <code>-output</code> <var>out_file</var></dt> 
<dd>Output is to file <var>out_file</var>.</dd> 
<dt><code>-tcp</code></dt> 
<dd>Output to the host is via TCP.</dd> 
<dt><code>-udp</code></dt> 
<dd>Output to the host is via UDP. [default]</dd> 
<dt><code>-stdout</code></dt> 
<dd>Output is to standard output. Forces <code>-quiet</code> and <code>-err stderr</code>.</dd> 
<dt><code>-i</code> <var>mcast_if</var>, <code>-mcastif</code> <var>mcast_if</var></dt> 
<dd>If output is via UDP, and <var>host</var> is a multicast address, then <var>mcast_if</var> is the IP address of the network interface to use. This may not be supported on some versions of Windows.</dd>
</dl> <h3>General Switches</h3>
<dl> 
<dt><code>-details</code></dt> 
<dd>Print out more detailed help information, including some less common options.</dd> 
<dt><code>-err stdout</code></dt> 
<dd>Write error messages to standard output (the default)</dd> 
<dt><code>-err stderr</code></dt> 
<dd>Write error messages to standard error (Unix traditional)</dd> 
<dt><code>-v</code>, <code>-verbose</code></dt> 
<dd>Output additional diagnostic messages</dd> 
<dt><code>-q</code>, <code>-quiet</code></dt> 
<dd>Suppress informational and warning messages</dd> 
<dt><code>-help</code></dt> 
<dd>Summarise the <var>subject</var>s that can be specified</dd> 
<dt><code>-help</code> <var>subject</var></dt> 
<dd>Show help on a particular subject</dd> 
<dt><code>-m</code> <var>max_pkts</var>, <code>-max</code> <var>max_pkts</var></dt> 
<dd>Maximum number of TS/PS packets to read. See -details for more information.</dd> 
<dt><code>-loop</code></dt> 
<dd>Play the input file repeatedly. Can be combined with <code>-max</code>.</dd>
</dl> <h2>SEE ALSO</h2>
<p>tsinfo(1), pcapreport(1)</p>
