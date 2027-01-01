---
title: "pcp_recovery_node(1)"
name: "pcp_recovery_node"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pcp_recovery_node/"
description: "pcp_recovery_node – attaches the given backend node with recovery"
---

<p>pcp_recovery_node – attaches the given backend node with recovery</p> <h2>SYNOPSIS</h2>
<pre><code>pcp_recovery_node [options...] [node_id]</code></pre><h2>DESCRIPTION</h2>
<p><b>pcp_recovery_node</b> attaches the given backend node with recovery. See Section 5.11, “Online Recovery”, in the documentation to set up necessary parameters of pgpool.conf.</p> <h2>OPTIONS</h2>
<p><b>-n </b><b></b><i>node_id</i> <br/> <b>--node-id=</b><b></b><i>node_id</i></p>
<p>The index of backend node.</p>
<p><b>Other options </b></p>
<p>See <b>pcp_common_options</b>(1).</p>
