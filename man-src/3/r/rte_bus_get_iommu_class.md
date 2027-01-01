---
title: "rte_bus_get_iommu_class(3)"
name: "rte_bus_get_iommu_class"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_bus_get_iommu_class/"
description: "rte_bus.h"
---

<p>rte_bus.h</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdio.h&gt;
#include &lt;rte_eal.h&gt;</code></pre><h3>Typedefs</h3><pre><code>typedef int(* rte_bus_cmp_t) (const struct rte_bus *bus, const void *data)</code></pre><h3>Functions</h3><pre><code>const char * rte_bus_name (const struct rte_bus *bus)
int rte_bus_scan (void)
int rte_bus_probe (void)
void rte_bus_dump (FILE *f)
struct rte_bus * rte_bus_find (const struct rte_bus *start, rte_bus_cmp_t cmp, const void *data)
struct rte_bus * rte_bus_find_by_device (const struct rte_device *dev)
struct rte_bus * rte_bus_find_by_name (const char *busname)
enum rte_iova_mode rte_bus_get_iommu_class (void)</code></pre><h2>Detailed Description</h2>
<p>DPDK device bus interface</p>

<p>This file exposes API and interfaces for bus abstraction over the devices and drivers in EAL.</p>
<p>Definition in file <b>rte_bus.h</b>.</p> <h2>Typedef Documentation</h2> <h3><b>typedef</b> int(* rte_bus_cmp_t) (const struct rte_bus *bus, const void *data)</h3>
<p>Bus comparison function.</p>

<p><b>Parameters</b></p>
<p><i>bus</i> Bus under test.
<br/>
<i>data</i> Data to compare against.</p>
<p><b>Returns</b></p>
<p>0 if the bus matches the data. !0 if the bus does not match. &lt;0 if ordering is possible and the bus is lower than the data. &gt;0 if ordering is possible and the bus is greater than the data.</p>
<p>Definition at line <b>80</b> of file <b>rte_bus.h</b>.</p> <h2>Function Documentation</h2> <h3>const char * rte_bus_name (const struct rte_bus * bus)</h3>
<p>Retrieve a bus name.</p>

<p><b>Parameters</b></p>
<p><i>bus</i> A pointer to a rte_bus structure.</p>
<p><b>Returns</b></p>
<p>A pointer to the bus name string.</p> <h3>int rte_bus_scan (void )</h3>
<p>Scan all the buses.</p>

<p><b>Returns</b></p>
<p>0 in case of success in scanning all buses !0 in case of failure to scan</p> <h3>int rte_bus_probe (void )</h3>
<p>For each device on the buses, perform a driver 'match' and call the driver-specific probe for device initialization.</p>

<p><b>Returns</b></p>
<p>0 for successful match/probe !0 otherwise</p> <h3>void rte_bus_dump (FILE * f)</h3>
<p>Dump information of all the buses registered with EAL.</p>

<p><b>Parameters</b></p>
<p><i>f</i> A valid and open output stream handle</p> <h3>struct rte_bus * rte_bus_find (const struct rte_bus * start, <b>rte_bus_cmp_t</b> cmp, const void * data)</h3>
<p>Bus iterator to find a particular bus.</p>

<p>This function compares each registered bus to find one that matches the data passed as parameter.</p>

<p>If the comparison function returns zero this function will stop iterating over any more buses. To continue a search the bus of a previous search can be passed via the start parameter.</p>

<p><b>Parameters</b></p>
<p><i>start</i> Starting point for the iteration.
<br/>
<i>cmp</i> Comparison function.
<br/>
<i>data</i> Data to pass to comparison function.</p>
<p><b>Returns</b></p>
<p>A pointer to a rte_bus structure or NULL in case no bus matches</p> <h3>struct rte_bus * rte_bus_find_by_device (const struct rte_device * dev)</h3>
<p>Find the registered bus for a particular device.</p> <h3>struct rte_bus * rte_bus_find_by_name (const char * busname)</h3>
<p>Find the registered bus for a given name.</p> <h3>enum <b>rte_iova_mode</b> rte_bus_get_iommu_class (void )</h3>
<p>Get the common iommu class of devices bound on to buses available in the system. RTE_IOVA_DC means that no preference has been expressed.</p>

<p><b>Returns</b></p>
<p>enum <b>rte_iova_mode</b> value.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
