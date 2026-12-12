---
title: "crm_node(8)"
name: "crm_node"
section: "8"
letter: "c"
url: "/docs/linux/man/8-crm_node/"
description: "Pacemaker – Part of the Pacemaker cluster resource manager"
---

<p>Pacemaker &#8211; Part of the Pacemaker cluster resource manager</p>
<h2>Synopsis</h2>
<p><code>crm_node</code> <i>command </i>[<i>options</i>]</p>
<h2>Description</h2>
<p>crm_node &#8211; Tool for displaying low-level node information</p>
<h2>Options</h2>
<dl>
<dt>-?, <code>--help</code></dt>
<dd>This text</dd>
<dt>-$, <code>--version</code></dt>
<dd>Version information</dd>
<dt><code>-V</code>, <code>--verbose</code></dt>
<dd>Increase debug output</dd>
<dt><code>-Q</code>, <code>--quiet</code></dt>
<dd>Essential output only</dd></dl>
<h3>Stack:</h3>
<dl>
<dt><code>-A</code>, <code>--openais</code></dt>
<dd>Only try connecting to an OpenAIS-based cluster</dd>
<dt><code>-C</code>, <code>--corosync</code></dt>
<dd>Only try connecting to an Corosync-based cluster</dd>
<dt><code>-H</code>, <code>--heartbeat</code></dt>
<dd>Only try connecting to a Heartbeat-based cluster</dd></dl>
<h3>Commands:</h3>
<dl>
<dt><code>-n</code>, <code>--name</code></dt>
<dd>Display the name used by the cluster for this node</dd>
<dt><code>-N</code>, <code>--name-for-id</code>=<i>value</i></dt>
<dd>Display the name used by the cluster for the node with the specified id</dd>
<dt><code>-e</code>, <code>--epoch</code></dt>
<dd>Display the epoch during which this node joined the cluster</dd>
<dt><code>-q</code>, <code>--quorum</code></dt>
<dd>Display a 1 if our partition has quorum, 0 if not</dd>
<dt><code>-l</code>, <code>--list</code></dt>
<dd>Display all known members (past and present) of this cluster (Not available for heartbeat clusters)</dd>
<dt><code>-p</code>, <code>--partition</code></dt>
<dd>Display the members of this partition</dd>
<dt><code>-i</code>, <code>--cluster-id</code></dt>
<dd>Display this node&#8217;s cluster id</dd>
<dt><code>-R</code>, <code>--remove</code>=<i>value</i></dt>
<dd>(Advanced) Remove the (stopped) node with the specified name from Pacemaker&#8217;s configuration and caches</dd></dl>
<p> In the case of Heartbeat, CMAN and Corosync 2.0, requires that the node has already been removed from the underlying cluster</p>
<h3>Additional Options:</h3>
<dl>
<dt> <code>-f</code>, <code>--force</code></dt></dl>
<h2>Author</h2>
<dd>Written by Andrew Beekhof</dd>
<h2>Reporting Bugs</h2>
<p>Report bugs to pacemaker [at] oss.clusterlabs.org</p>
