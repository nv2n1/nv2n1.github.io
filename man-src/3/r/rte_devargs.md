---
title: "rte_devargs(3)"
name: "rte_devargs"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_devargs/"
description: "rte_devargs"
---

<p>rte_devargs</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_devargs.h&gt;</code></pre><h3>Public Member Functions</h3><p>RTE_TAILQ_ENTRY (rte_devargs) next</p><h3>Data Fields</h3><p>enum rte_devtype type enum rte_dev_policy policy char name [RTE_DEV_NAME_MAX_LEN] struct rte_bus * bus struct rte_class * cls const char * bus_str const char * cls_str char * data</p><h2>Detailed Description</h2>
<p>Structure that stores a device given by the user with its arguments</p>

<p>A user device is a physical or a virtual device given by the user to the DPDK application at startup through command line arguments.</p>

<p>The structure stores the configuration of the device, its PCI identifier if it's a PCI device or the driver name if it's a virtual device.</p>
<p>Definition at line <b>72</b> of file <b>rte_devargs.h</b>.</p> <h2>Member Function Documentation</h2> <h3>RTE_TAILQ_ENTRY (<b>rte_devargs</b> )</h3>
<p>Next in list.</p> <h2>Field Documentation</h2> <h3>enum <b>rte_devtype</b> type</h3>
<p>Type of device.</p>
<p>Definition at line <b>76</b> of file <b>rte_devargs.h</b>.</p> <h3>enum <b>rte_dev_policy</b> policy</h3>
<p>Device policy.</p>
<p>Definition at line <b>78</b> of file <b>rte_devargs.h</b>.</p> <h3>char name[RTE_DEV_NAME_MAX_LEN]</h3>
<p>Name of the device.</p>
<p>Definition at line <b>80</b> of file <b>rte_devargs.h</b>.</p> <h3>const char* args</h3>
<p>legacy name.</p>
<p>Definition at line <b>82</b> of file <b>rte_devargs.h</b>.</p> <h3>const char* drv_str</h3>
<p>driver-related part of device string.</p>
<p>Definition at line <b>83</b> of file <b>rte_devargs.h</b>.</p> <h3>struct rte_bus* bus</h3>
<p>bus handle.</p>
<p>Definition at line <b>85</b> of file <b>rte_devargs.h</b>.</p> <h3>struct <b>rte_class</b>* cls</h3>
<p>class handle.</p>
<p>Definition at line <b>86</b> of file <b>rte_devargs.h</b>.</p> <h3>const char* bus_str</h3>
<p>bus-related part of device string.</p>
<p>Definition at line <b>87</b> of file <b>rte_devargs.h</b>.</p> <h3>const char* cls_str</h3>
<p>class-related part of device string.</p>
<p>Definition at line <b>88</b> of file <b>rte_devargs.h</b>.</p> <h3>char* data</h3>
<p>raw string including bus, class and driver parts.</p>
<p>Definition at line <b>89</b> of file <b>rte_devargs.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
