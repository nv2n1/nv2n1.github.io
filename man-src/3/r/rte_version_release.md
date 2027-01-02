---
title: "rte_version_release(3)"
name: "rte_version_release"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_version_release/"
description: "rte_version.h"
---

<p>rte_version.h</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;string.h&gt;
#include &lt;stdio.h&gt;</code></pre><h3>Macros</h3><pre><code>#define RTE_VERSION_NUM(a, b, c, d)
#define RTE_VERSION</code></pre><h3>Functions</h3><pre><code>const char * rte_version_prefix (void)
unsigned int rte_version_year (void)
unsigned int rte_version_month (void)
unsigned int rte_version_minor (void)
const char * rte_version_suffix (void)
unsigned int rte_version_release (void)
const char * rte_version (void)</code></pre><h2>Detailed Description</h2>
<p>Definitions of DPDK version numbers</p>
<p>Definition in file <b>rte_version.h</b>.</p> <h2>Macro Definition Documentation</h2> <h3>#define RTE_VERSION_NUM( a, b, c, d)</h3>
<p><b>Value:</b></p>
<pre>((a) &lt;&lt; 24 | (b) &lt;&lt; 16 | (c) &lt;&lt; 8 | (d))</pre>

<p>Macro to compute a version number usable for comparisons</p>
<p>Definition at line <b>23</b> of file <b>rte_version.h</b>.</p> <h3>#define RTE_VERSION</h3>
<p><b>Value:</b></p>
<pre>            RTE_VERSION_NUM( \
            RTE_VER_YEAR, \
            RTE_VER_MONTH, \
            RTE_VER_MINOR, \
            RTE_VER_RELEASE)</pre>

<p>All version numbers in one to compare with <b>RTE_VERSION_NUM()</b></p>
<p>Definition at line <b>28</b> of file <b>rte_version.h</b>.</p> <h2>Function Documentation</h2> <h3>const char * rte_version_prefix (void )</h3>
<p>Function to return DPDK version prefix string</p> <h3>unsigned int rte_version_year (void )</h3>
<p>Function to return DPDK version year</p> <h3>unsigned int rte_version_month (void )</h3>
<p>Function to return DPDK version month</p> <h3>unsigned int rte_version_minor (void )</h3>
<p>Function to return DPDK minor version number</p> <h3>const char * rte_version_suffix (void )</h3>
<p>Function to return DPDK version suffix for any release candidates</p> <h3>unsigned int rte_version_release (void )</h3>
<p>Function to return DPDK version release candidate value</p> <h3>const char * rte_version (void )</h3>
<p>Function returning version string</p>
<p><b>Returns</b></p>
<p>DPDK version string</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
