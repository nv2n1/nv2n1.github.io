---
title: "rte_hypervisor_get_name(3)"
name: "rte_hypervisor_get_name"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_hypervisor_get_name/"
description: "rte_hypervisor.h"
---

<p>rte_hypervisor.h</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><pre><code>enum rte_hypervisor rte_hypervisor_get (void)
const char * rte_hypervisor_get_name (enum rte_hypervisor id)</code></pre><h2>Detailed Description</h2>
<p>Hypervisor awareness.</p>
<p>Definition in file <b>rte_hypervisor.h</b>.</p> <h2>Function Documentation</h2> <h3>enum rte_hypervisor rte_hypervisor_get (void )</h3>
<p>Get the id of hypervisor it is running on.</p> <h3>const char * rte_hypervisor_get_name (enum rte_hypervisor id)</h3>
<p>Get the name of a given hypervisor id.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
