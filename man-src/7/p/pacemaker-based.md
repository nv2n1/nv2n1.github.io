---
title: "pacemaker-based(7)"
name: "pacemaker-based"
section: "7"
letter: "p"
url: "/docs/linux/man/7-pacemaker-based/"
description: "pacemaker-based – Cluster Information Base manager options"
---

<p>pacemaker-based – Cluster Information Base manager options</p> <h2>SYNOPSIS</h2>
<pre><code>[enable-acl=boolean] [cluster-ipc-limit=integer]</code></pre><h2>DESCRIPTION</h2>
<p>Cluster options used by Pacemaker's Cluster Information Base manager</p> <h2>SUPPORTED PARAMETERS</h2>
<p><b>enable-acl</b> = boolean [false]</p>
<p>Enable Access Control Lists (ACLs) for the CIB</p>
<p><b>cluster-ipc-limit</b> = integer [500]</p>
<p>Maximum IPC message backlog before disconnecting a cluster daemon</p><p>Raise this if log has &quot;Evicting client&quot; messages for cluster daemon PIDs (a good value is the number of resources in the cluster multiplied by the number of nodes).</p> <h2>AUTHOR</h2>
<p><b>Andrew Beekhof</b> &lt;andrew@beekhof.net&gt;</p>
<p>Author.</p>
