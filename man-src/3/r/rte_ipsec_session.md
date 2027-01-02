---
title: "rte_ipsec_session(3)"
name: "rte_ipsec_session"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_ipsec_session/"
description: "rte_ipsec_session"
---

<p>rte_ipsec_session</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_ipsec.h&gt;</code></pre><h3>Data Fields</h3><p>struct rte_ipsec_sa * sa enum rte_security_session_action_type type union { }; struct rte_ipsec_sa_pkt_func pkt_func</p><h2>Detailed Description</h2>
<p><b>rte_ipsec_session</b> is an aggregate structure that defines particular IPsec Security Association IPsec (SA) on given security/crypto device:</p>
<ul> <li>pointer to the SA object</li> <li>security session action type</li> <li>pointer to security/crypto session, plus other related data</li> <li>session/device specific functions to prepare/process IPsec packets.</li>
</ul>
<p>Definition at line <b>78</b> of file <b>rte_ipsec.h</b>.</p> <h2>Field Documentation</h2> <h3>struct rte_ipsec_sa* sa</h3>
<p>SA that session belongs to. Note that multiple sessions can belong to the same SA.</p>
<p>Definition at line <b>83</b> of file <b>rte_ipsec.h</b>.</p> <h3>enum <b>rte_security_session_action_type</b> type</h3>
<p>session action type</p>
<p>Definition at line <b>85</b> of file <b>rte_ipsec.h</b>.</p> <h3>union { ... }</h3>
<p>session and related data</p> <h3>struct <b>rte_ipsec_sa_pkt_func</b> pkt_func</h3>
<p>functions to prepare/process IPsec packets</p>
<p>Definition at line <b>99</b> of file <b>rte_ipsec.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
