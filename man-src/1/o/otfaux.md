---
title: "otfaux(1)"
name: "otfaux"
section: "1"
letter: "o"
url: "/docs/linux/man/1-otfaux/"
description: "otfaux – Append snapshots and statistics to an OTF trace"
---

<p>otfaux – Append snapshots and statistics to an OTF trace</p> <h2>DESCRIPTION</h2>
<dl> 
 
<dd>otfaux - Append snapshots and statistics to an existing OTF trace</dd> 
 
<dd>at given 'break' time stamps.</dd> 
 
<dd>Syntax: otfaux [options] &lt;input file name&gt;</dd> 
 
<dd>options:</dd>
</dl>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message</dd> 
<dt><b>-V</b></dt> 
<dd>show OTF version</dd> 
<dt><b>-b</b> &lt;size&gt;</dt> 
<dd>buffer size for read and write operations</dd> 
<dt><b>-n</b> &lt;n&gt;</dt> 
<dd>number of breaks (distributed regularly) if <b>-p</b> and <b>-t</b> are not set, the default for <b>-n</b> is 200 breaks</dd> 
<dt><b>-p</b> &lt;p&gt;</dt> 
<dd>create break every 'p' ticks (if both, <b>-n</b> and <b>-p</b> are specified the one producing more breaks wins)</dd> 
<dt><b>-t</b> &lt;t&gt;</dt> 
<dd>define (additional) break at given time stamp</dd> 
<dt><b>-F</b></dt> 
<dd>force overwrite old snapshots and statistics</dd> 
<dt><b>-R</b></dt> 
<dd>delete existing snapshots and statistics only</dd> 
<dt><b>-f</b> &lt;n&gt;</dt> 
<dd>max number of filehandles output</dd> 
<dt><b>--funcgroups</b></dt> 
<dd>create functiongroup summaries instead of function summaries</dd> 
<dt><b>--filegroups</b></dt> 
<dd>create file group summaries instead of file summaries</dd> 
<dt><b>-v</b></dt> 
<dd>verbose mode, print break time stamps</dd> 
<dt><b>-a</b></dt> 
<dd>show advancing progress during operation</dd>
</dl>
<p><b>-o</b> &lt;namestub&gt; makes a copy of the input trace</p>
<dl> 
<dt><b>--thumbnail-procs</b> &lt;n&gt;</dt> 
<dd>upper bound for the number of processes in the thumbnail</dd> 
<dt><b>--thumbnail-samples</b> &lt;n&gt;</dt> 
<dd>upper bound for the number of sampling points in the thumbnail</dd> 
<dt><b>--inline-snapshots</b></dt> 
<dd>produces inline snapshots (requires the <b>-o</b> option)</dd> 
<dt><b>--match-messages</b></dt> 
<dd>attach receive time information to send events (requires the <b>-o</b> option)</dd> 
<dt><b>--snapshots</b></dt> 
<dd>write snapshots and a thumbnail but NO statistics (default mode)</dd> 
<dt><b>--thumbnail</b></dt> 
<dd>write ONLY a thumbnail</dd> 
<dt><b>--statistics</b></dt> 
<dd>write ONLY statistics but NO snapshots or a thumbnail</dd> 
<dt><b>--all</b></dt> 
<dd>write snapshots, a thumbnail, and statistics</dd> 
<dt><b>-s</b> a[,b]*</dt> 
<dd>regard given streams only when computing statistics. expects a single token or comma separated list. this implies the '--statistics' option!</dd> 
<dt><b>-l</b></dt> 
<dd>list existing stream tokens</dd>
</dl>
