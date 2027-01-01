---
title: "crm_node(8)"
name: "crm_node"
section: "8"
letter: "c"
url: "/docs/linux/man/8-crm_node/"
description: "Pacemaker – Part of the Pacemaker cluster resource manager"
---

<p>Pacemaker – Part of the Pacemaker cluster resource manager</p> <h2>SYNOPSIS</h2>
<pre><code>crm_node [command] [options]</code></pre><h2>DESCRIPTION</h2>
<p>crm_node - Tool for displaying low-level node information</p> <h2>OPTIONS</h2> <h3>Help Options:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Show help options</dd> 
<dt><b>--help-all</b></dt> 
<dd>Show all help options</dd> 
<dt><b>--help-output</b></dt> 
<dd>Show output help</dd> 
<dt><b>--help-commands</b></dt> 
<dd>Show command help</dd> 
<dt><b>--help-additional</b></dt> 
<dd>Show additional options</dd>
</dl> <h3>Output Options:</h3>
<dl> 
<dt><b>--output-as</b>=<i>FORMAT</i></dt> 
<dd>Specify output format as one of: text (default), xml</dd> 
<dt><b>--output-to</b>=<i>DEST</i></dt> 
<dd>Specify file name for output (or &quot;-&quot; for stdout)</dd>
</dl> <h3>Commands:</h3>
<dl> 
<dt><b>-i</b>, <b>--cluster-id</b></dt> 
<dd>Display this node's cluster id</dd> 
<dt><b>-l</b>, <b>--list</b></dt> 
<dd>Display all known members (past and present) of this cluster</dd> 
<dt><b>-n</b>, <b>--name</b></dt> 
<dd>Display the name used by the cluster for this node</dd> 
<dt><b>-p</b>, <b>--partition</b></dt> 
<dd>Display the members of this partition</dd> 
<dt><b>-q</b>, <b>--quorum</b></dt> 
<dd>Display a 1 if our partition has quorum, 0 if not</dd> 
<dt><b>-N</b>, <b>--name-for-id</b>=<i>ID</i></dt> 
<dd>Display the name used by the cluster for the node with the specified ID</dd> 
<dt><b>-R</b>, <b>--remove</b>=<i>NAME</i></dt> 
<dd>(Advanced) Remove the (stopped) node with the specified name from Pacemaker's configuration and caches (the node must already have been removed from the underlying cluster stack configuration</dd>
</dl> <h3>Additional Options:</h3>
<p><b>-f</b>, <b>--force</b></p> <h3>Application Options:</h3>
<dl> 
<dt>-$, <b>--version</b></dt> 
<dd>Display software version and exit</dd> 
<dt><b>-V</b>, <b>--verbose</b></dt> 
<dd>Increase debug output (may be specified multiple times)</dd> 
<dt><b>-Q</b>, <b>--quiet</b></dt> 
<dd>Be less descriptive in output.</dd>
</dl> <h2>AUTHOR</h2>
<p>Written by Andrew Beekhof and the Pacemaker project contributors</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to https://bugs.clusterlabs.org/enter_bug.cgi?product=Pacemaker</p>
