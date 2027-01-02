---
title: "tsfilter.tstools(1)"
name: "tsfilter-tstools"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tsfilter-tstools/"
description: "tsfilter – Output a filtered or truncated version of a transport stream"
---

<p><code>tsfilter</code> – Output a filtered or truncated version of a transport stream</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>tsfilter</code></td> <td>[<code>-verbose</code> | <code>-v</code>] [<code>-i</code> <var>in_file</var>] [<code>-o</code> <var>out_file</var>] [<code>-max</code> <var>max_pkts</var> | <code>-m</code> <var>max_pkts</var>] [<code>-!</code> | <code>-invert</code>] <var>pid_no</var> [<var>pid_no</var>] ...</td> </tr>
</table><h2>DESCRIPTION</h2>
<p>Filter the given <var>pid_no</var>s out of stdin and write the result on stdout.</p>
<dl> 
<dt><code>-i</code> <var>in_file</var></dt> 
<dd>Take input from this file and not stdin.</dd> 
<dt><code>-o</code> <var>out_file</var></dt> 
<dd>Send output to this file and not stdout.</dd> 
<dt><code>-v</code>, <code>-verbose</code></dt> 
<dd>Be verbose.</dd> 
<dt><code>-m</code> <var>max_pkts,</var> <code>-max</code> <var>max_pkts</var></dt> 
<dd>All packets after the nth are regarded as not matching any pids.</dd> 
<dt><code>-!</code>, <code>-invert</code></dt> 
<dd>Invert whatever your decision was before applying it - the output contains only pids not in the list up to max packets and all packets in the input from then on.</dd>
</dl> <h2>SEE ALSO</h2>
<p>esdots(1),</p>
