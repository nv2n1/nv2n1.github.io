---
title: "rte_security_session_conf(3)"
name: "rte_security_session_conf"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_security_session_conf/"
description: "rte_security_session_conf"
---

<p>rte_security_session_conf</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_security.h&gt;</code></pre><h3>Data Fields</h3><p>enum rte_security_session_action_type action_type enum rte_security_session_protocol protocol union { }; struct rte_crypto_sym_xform * crypto_xform void * userdata</p><h2>Detailed Description</h2>
<p>Security session configuration</p>
<p>Definition at line <b>773</b> of file <b>rte_security.h</b>.</p> <h2>Field Documentation</h2> <h3>enum <b>rte_security_session_action_type</b> action_type</h3>
<p>Type of action to be performed on the session</p>
<p>Definition at line <b>774</b> of file <b>rte_security.h</b>.</p> <h3>enum <b>rte_security_session_protocol</b> protocol</h3>
<p>Security protocol to be configured</p>
<p>Definition at line <b>776</b> of file <b>rte_security.h</b>.</p> <h3>union { ... }</h3>
<p>Configuration parameters for security session</p> <h3>struct <b>rte_crypto_sym_xform</b>* crypto_xform</h3>
<p>Security Session Crypto Transformations. NULL in case of MACsec.</p>
<p>Definition at line <b>786</b> of file <b>rte_security.h</b>.</p> <h3>void* userdata</h3>
<p>Application specific userdata to be saved with session</p>
<p>Definition at line <b>788</b> of file <b>rte_security.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
