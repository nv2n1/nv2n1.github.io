---
title: "elogtool(8)"
name: "elogtool"
section: "8"
letter: "e"
url: "/docs/linux/man/8-elogtool/"
description: "elogtool – utility for managing elog events"
---

<p>elogtool – utility for managing elog events</p> <h2>SYNOPSIS</h2>
<pre><code>elogtool COMMAND [[-U] -f &lt;filename&gt;]
elogtool [-h]</code></pre><h2>DESCRIPTION</h2>
<p>utility to read and edit elog events from a file or flashrom</p> <h2>COMMANDS</h2>
<dl> 
<dt><b>list</b></dt> 

</dl>
<p>lists all the event logs in human readable format</p>
<dl> 
<dt><b>clear</b></dt> 

</dl>
<p>clears all the event logs</p>
<dl> 
<dt><b>add</b> &lt;event_type&gt; [event_data]</dt> 

</dl>
<p>add an entry to the event log</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-f</b>, <b>--file</b> &lt;filename&gt;</dt> 

</dl> <pre>File that holds event log partition.
If empty it will try to read/write from/to the RW_ELOG using flashrom.</pre> <dl> 
<dt><b>-U</b>, <b>--utc</b></dt> 

</dl> <pre>Print timestamps in UTC time zone</pre> <dl> 
<dt><b>-h</b>, <b>--help</b></dt> 

</dl> <pre>Print this help</pre> <h2>AUTHORS</h2>
<pre>coresystems GmbH.
Man page written by Ahmad Khalifa.</pre>
