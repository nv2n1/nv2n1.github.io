---
title: "lamshrink(1)"
name: "lamshrink"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lamshrink/"
description: "lamshrink – Shrink a LAM universe."
---

<p>lamshrink – Shrink a LAM universe.</p> <h2>SYNOPSIS</h2>
<pre><code>lamshrink [-dhv] [-w delay] nodeid</code></pre><h2>OPTIONS</h2>
<dl> 
<dt><b>-d</b></dt> 
<dd>Print detailed debugging information.</dd> 
<dt><b>-h</b></dt> 
<dd>Print useful information on this command.</dd> 
<dt><b>-v</b></dt> 
<dd>Be verbose.</dd> 
<dt><b>-w delay</b></dt> 
<dd>Notify processes on the doomed node and pause for delay seconds before proceeding.</dd> 
<dt><b>nodeid</b></dt> 
<dd>Remove the LAM node with this ID.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>An existing LAM session, initiated by lamboot(1), can be shrunk to include less nodes with <i>lamshrink</i>. One node is removed for each invocation. At a minimum, the node ID is given on the command line. Once <i>lamshrink</i> completes, the node ID is invalid across the remaining nodes (as can be seen by running lamnodes(1)).</p>
<p>Existing application processes on the target node can be warned of impending shutdown with the -w option. A LAM signal (SIGFUSE) will be sent to these processes and <i>lamshrink</i> will then pause for the given number of seconds before proceeding with removing the node. By default, SIGFUSE is ignored. A different handler can be installed with ksignal(2).</p>
<p>All application processes on all remaining nodes are always informed of the death of a node. This is also done with a signal (SIGSHRINK), which by default causes a process's runtime route cache to be flushed (to remove any cached information on the dead node). If this signal is re-vectored for the purpose of fault tolerance, the old handler should be called at the beginning of the new handler. The signal does not, by itself, give the process information on which node has been removed. One technique for getting this information is to query the router for information on all relevant nodes using getroute(2). The dead node will cause this routine to return an error.</p> <h3>FAULT TOLERANCE</h3>
<p>If enabled with lamboot(1), LAM will watch for nodes that fail. The procedure for removing a node that has failed is the same as <i>lamshrink</i> after the warning step. In particular, the SIGSHRINK signal is delivered.</p> <h2>EXAMPLES</h2>
<dl> 
<dt>lamshrink -v n1 Remove LAM on n1. Report about important steps as</dt> 
<dd>they are done.</dd> 
<dt>lamshrink n30 -w 10</dt> 
<dd>Inform all processes on LAM node 30, that the node will be dead in 10 seconds. Wait 10 seconds and remove the node. Operate silently.</dd>
</dl> <h2>SEE ALSO</h2>
<p>lamboot(1), lamnodes(1), ksignal(2), getroute(2)</p>
