---
title: "tping(1)"
name: "tping"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tping/"
description: "tping – Send echo messages to LAM nodes."
---

<p>tping – Send echo messages to LAM nodes.</p> <h2>SYNOPSIS</h2>
<pre><code>tping [-hv] [-c count] [-d delay] [-l length] nodes</code></pre><h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b></dt> 
<dd>Print the command help menu.</dd> 
<dt><b>-v</b></dt> 
<dd>Turn OFF verbose mode.</dd> 
<dt><b>-c count</b></dt> 
<dd>Send count messages.</dd> 
<dt><b>-d delay</b></dt> 
<dd>Delay delay seconds between each message.</dd> 
<dt><b>-l length</b></dt> 
<dd>Each message is length bytes long.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The <i>tping</i> command sends messages to, and collects replies from, a list of nodes, via the LAM echo server. It is similar to the UNIX <a href="/docs/linux/man/8-ping/">ping</a>(8) command, and is used as a quick diagnosis of the LAM network.</p>
<p>Unless options are specified, <i>tping</i> sends a 1 byte message an infinite number of times, displaying the roundtrip time of each message as it completes, with a delay of 1 second between roundtrips. After the loop is broken (with keyboard interrupt, eg: ^C), <i>tping</i> prints statistics about all roundtrip messages.</p> <h2>EXAMPLES</h2>
<dl> 
<dt>tping h</dt> 
<dd>Echo messages to the local node.</dd> 
<dt>tping -v n7 -l 1000 -c 10</dt> 
<dd>Echo 1000 byte messages to node 7. Stay silent while working. Stop after 10 roundtrips and report statistics.</dd>
</dl> <h2>BUGS</h2>
<p>There is no built-in timeout and <i>tping</i> will wait forever to receive an echo. If no echo is received, due to a dead link or node, <i>tping</i> hangs. Stop the process with a keyboard suspend signal (eg: ^Z) and terminate LAM with lamhalt(1) or lamwipe(1) (although the use of lamwipe(1) is deprecated).</p> <h2>SEE ALSO</h2>
<p>lamhalt(1), lamwipe(1)</p>
