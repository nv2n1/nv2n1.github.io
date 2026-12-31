---
title: "corosync-cpgtool(8)"
name: "corosync-cpgtool"
section: "8"
letter: "c"
url: "/docs/linux/man/8-corosync-cpgtool/"
description: "corosync-cpgtool – A tool for displaying cpg groups and members."
---

<p>corosync-cpgtool – A tool for displaying cpg groups and members.</p> <h2>SYNOPSIS</h2>
<pre><code>corosync-cpgtool [-d delimiter] [-e] [-n] [-h]</code></pre><h2>DESCRIPTION</h2>
<p><b>corosync-cpgtool</b> A tool for displaying cpg groups and members.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-d</b></dt> 
<dd>Delimiter between fields.</dd> 
<dt><b>-e</b></dt> 
<dd>Don't escape unprintable characters in group name.</dd> 
<dt><b>-n</b></dt> 
<dd>Display only all existing group names.</dd> 
<dt><b>-h</b></dt> 
<dd>Display this help.</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>Display the groups and process that belong to those cpg groups.</dt> 
<dd>$ corosync-cpgtool <br/> Group Name	 PID	 Node ID <br/> example-group <br/> 2515	 191146176 (192.168.100.11) <br/> 2471	 207923392 (192.168.100.12)</dd> 
<dt>Get a comma-delimited list.</dt> 
<dd>$ corosync-cpgtool -d &quot;,&quot; <br/> GRP_NAME,PID,NODEID <br/> example-group,2515,191146176 <br/> example-group,2471,207923392</dd> 
<dt>Just get the group names</dt> 
<dd>$ corosync-cpgtool -n <br/> example-group</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>corosync_overview</b>(7),</p> <h2>AUTHOR</h2>
<p>Angus Salkeld</p>
