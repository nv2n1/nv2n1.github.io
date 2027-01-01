---
title: "RTE_REGEXDEV_REGISTERED(3)"
name: "rte_regexdev_registered"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_regexdev_registered/"
description: "rte_regexdev_core.h"
---

<p>rte_regexdev_core.h</p> <h2>SYNOPSIS</h2>
<h3>Data Structures</h3><p>struct rte_regexdev_ops</p><h3>Enumerations</h3><p>enum rte_regexdev_state { RTE_REGEXDEV_UNUSED = 0, RTE_REGEXDEV_REGISTERED, RTE_REGEXDEV_READY }</p><h2>Detailed Description</h2>
<p>RTE RegEx Device internal header.</p>

<p>This header contains internal data types, that are used by the RegEx devices in order to expose their ops to the class.</p>

<p>Applications should not use these API directly.</p>
<p>Definition in file <b>rte_regexdev_core.h</b>.</p> <h2>Enumeration Type Documentation</h2> <h3>enum <b>rte_regexdev_state</b></h3>
<p>Possible states of a RegEx device.</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>RTE_REGEXDEV_UNUSED </i></b></dt> 
<dd>Device is unused.</dd> 
<dt><b><i>RTE_REGEXDEV_REGISTERED </i></b></dt> 
<dd>Device is registered, but not ready to be used.</dd> 
<dt><b><i>RTE_REGEXDEV_READY </i></b></dt> 
<dd>Device is ready for use. This is set by the PMD.</dd>
</dl>
<p>Definition at line <b>132</b> of file <b>rte_regexdev_core.h</b>.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
