---
title: "rte_pmd_i40e_mb_event_param(3)"
name: "rte_pmd_i40e_mb_event_param"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_pmd_i40e_mb_event_param/"
description: "rte_pmd_i40e_mb_event_param"
---

<p>rte_pmd_i40e_mb_event_param</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_pmd_i40e.h&gt;</code></pre><h3>Data Fields</h3><p>uint16_t vfid uint16_t msg_type uint16_t retval void * msg uint16_t msglen</p><h2>Detailed Description</h2>
<p>Data sent to the user application when the callback is executed.</p>
<p>Definition at line <b>38</b> of file <b>rte_pmd_i40e.h</b>.</p> <h2>Field Documentation</h2> <h3>uint16_t vfid</h3>
<p>Virtual Function number</p>
<p>Definition at line <b>39</b> of file <b>rte_pmd_i40e.h</b>.</p> <h3>uint16_t msg_type</h3>
<p>VF to PF message type, see virtchnl_ops</p>
<p>Definition at line <b>40</b> of file <b>rte_pmd_i40e.h</b>.</p> <h3>uint16_t retval</h3>
<p>return value</p>
<p>Definition at line <b>41</b> of file <b>rte_pmd_i40e.h</b>.</p> <h3>void* msg</h3>
<p>pointer to message</p>
<p>Definition at line <b>42</b> of file <b>rte_pmd_i40e.h</b>.</p> <h3>uint16_t msglen</h3>
<p>length of the message</p>
<p>Definition at line <b>43</b> of file <b>rte_pmd_i40e.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
