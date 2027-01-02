---
title: "rte_mldev_core.h(3)"
name: "rte_mldev_core-h"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_mldev_core-h/"
description: "rte_mldev_core.h"
---

<p>rte_mldev_core.h</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdint.h&gt;
#include &lt;dev_driver.h&gt;
#include &lt;rte_common.h&gt;
#include &lt;rte_log.h&gt;
#include &lt;rte_mldev.h&gt;</code></pre><h3>Typedefs</h3><pre><code>typedef int(* mldev_info_get_t) (struct rte_ml_dev *dev, struct rte_ml_dev_info *dev_info)</code></pre><h2>Detailed Description</h2>
<p>MLDEV internal header</p>

<p>This file contains MLDEV private data structures and macros.</p>

<p><b>Note</b></p>
<p>These APIs are for MLDEV PMDs and library only.</p>
<p>Definition in file <b>rte_mldev_core.h</b>.</p> <h2>Typedef Documentation</h2> <h3><b>typedef</b> int(* mldev_info_get_t) (struct rte_ml_dev *dev, struct <b>rte_ml_dev_info</b> *dev_info)</h3>
<p>Definitions of all functions exported by a driver through the generic structure of type <i>ml_dev_ops</i> supplied in the <i>rte_ml_dev</i> structure associated with a device.</p>
<p>Definition at line <b>110</b> of file <b>rte_mldev_core.h</b>.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
