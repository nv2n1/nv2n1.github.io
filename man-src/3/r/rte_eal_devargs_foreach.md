---
title: "RTE_EAL_DEVARGS_FOREACH(3)"
name: "rte_eal_devargs_foreach"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_eal_devargs_foreach/"
description: "rte_devargs.h"
---

<p>rte_devargs.h</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdio.h&gt;
#include &lt;rte_dev.h&gt;</code></pre><h3>Data Structures</h3><p>struct rte_devargs</p><h3>Macros</h3><pre><code>#define RTE_DEVARGS_KEY_BUS 'bus'
#define RTE_DEVARGS_KEY_CLASS 'class'
#define RTE_DEVARGS_KEY_DRIVER 'driver'
#define RTE_EAL_DEVARGS_FOREACH(busname, da)</code></pre><h3>Enumerations</h3><p>enum rte_devtype</p><h3>Functions</h3><pre><code>int rte_devargs_parse (struct rte_devargs *da, const char *dev)
int rte_devargs_parsef (struct rte_devargs *da, const char *format,...) __rte_format_printf(2
int void rte_devargs_reset (struct rte_devargs *da)
int rte_devargs_insert (struct rte_devargs **da)
int rte_devargs_add (enum rte_devtype devtype, const char *devargs_str)
int rte_devargs_remove (struct rte_devargs *devargs)
unsigned int rte_devargs_type_count (enum rte_devtype devtype)
void rte_devargs_dump (FILE *f)
struct rte_devargs * rte_devargs_next (const char *busname, const struct rte_devargs *start)</code></pre><h2>Detailed Description</h2>
<p>RTE devargs: list of devices and their user arguments</p>

<p>This file stores a list of devices and their arguments given by the user when a DPDK application is started. These devices can be PCI devices or virtual devices. These devices are stored at startup in a list of <b>rte_devargs</b> structures.</p>
<p>Definition in file <b>rte_devargs.h</b>.</p> <h2>Macro Definition Documentation</h2> <h3>#define RTE_DEVARGS_KEY_BUS 'bus'</h3>
<p>Bus type key in global devargs syntax.</p>

<p>Legacy devargs parser doesn't use this key as bus type is resolved as first optional value separated by &quot;:&quot;.</p>
<p>Definition at line <b>35</b> of file <b>rte_devargs.h</b>.</p> <h3>#define RTE_DEVARGS_KEY_CLASS 'class'</h3>
<p>Class type key in global devargs syntax.</p>

<p>Legacy devargs parser doesn't parse class type. PMD is encouraged to use this key to resolve class type.</p>
<p>Definition at line <b>43</b> of file <b>rte_devargs.h</b>.</p> <h3>#define RTE_DEVARGS_KEY_DRIVER 'driver'</h3>
<p>Driver type key in global devargs syntax.</p>

<p>Legacy devargs parser doesn't parse driver type. PMD is encouraged to use this key to resolve driver type.</p>
<p>Definition at line <b>51</b> of file <b>rte_devargs.h</b>.</p> <h3>#define RTE_EAL_DEVARGS_FOREACH( busname, da)</h3>
<p><b>Value:</b></p>
<pre>    for (da = rte_devargs_next(busname, NULL); \
         da != NULL; \
         da = rte_devargs_next(busname, da)) \</pre>

<p>Iterate over all <b>rte_devargs</b> for a specific bus.</p>
<p>Definition at line <b>261</b> of file <b>rte_devargs.h</b>.</p> <h2>Enumeration Type Documentation</h2> <h3>enum <b>rte_devtype</b></h3>
<p>Type of generic device</p>
<p>Definition at line <b>56</b> of file <b>rte_devargs.h</b>.</p> <h2>Function Documentation</h2> <h3>int rte_devargs_parse (struct <b>rte_devargs</b> * da, const char * dev)</h3>
<p>Parse a device string.</p>

<p>Verify that a bus is capable of handling the device passed in argument. Store which bus will handle the device, its name and the eventual device parameters.</p>

<p>The syntax is:</p>

<pre>bus:device_identifier,arg1=val1,arg2=val2
</pre>
<p>where &quot;bus:&quot; is the bus name followed by any character separator. The bus name is optional. If no bus name is specified, each bus will attempt to recognize the device identifier. The first one to succeed will be used.</p>

<p>Examples:</p>

<pre>pci:0000:05.00.0,arg=val
05.00.0,arg=val
vdev:net_ring0
</pre>
<p><b>Parameters</b></p>
<p><i>da</i> The devargs structure holding the device information.
<br/>
<i>dev</i> String describing a device.</p>
<p><b>Returns</b></p> <ul> <li>0 on success.</li> <li>Negative errno on error.</li>
</ul> <h3>int rte_devargs_parsef (struct <b>rte_devargs</b> * da, const char * format, ...)</h3>
<p>Parse a device string.</p>

<p>Verify that a bus is capable of handling the device passed in argument. Store which bus will handle the device, its name and the eventual device parameters.</p>

<p>The device string is built with a printf-like syntax.</p>

<p>The syntax is:</p>

<pre>bus:device_identifier,arg1=val1,arg2=val2
</pre>
<p>where &quot;bus:&quot; is the bus name followed by any character separator. The bus name is optional. If no bus name is specified, each bus will attempt to recognize the device identifier. The first one to succeed will be used.</p>

<p>Examples:</p>

<pre>pci:0000:05.00.0,arg=val
05.00.0,arg=val
vdev:net_ring0
</pre>
<p><b>Parameters</b></p>
<p><i>da</i> The devargs structure holding the device information.
<br/>
<i>format</i> Format string describing a device.</p>
<p><b>Returns</b></p> <ul> <li>0 on success.</li> <li>Negative errno on error.</li>
</ul> <h3>int void rte_devargs_reset (struct <b>rte_devargs</b> * da)</h3>
<p>Free resources in devargs.</p>

<p><b>Parameters</b></p>
<p><i>da</i> The devargs structure holding the device information.</p> <h3>int rte_devargs_insert (struct <b>rte_devargs</b> ** da)</h3>
<p>Insert an <b>rte_devargs</b> in the global list.</p>

<p><b>Parameters</b></p>
<p><i>da</i> The devargs structure to insert. If a devargs for the same device is already inserted, it will be updated and returned. It means *da pointer can change.</p>
<p><b>Returns</b></p> <ul> <li>0 on success</li> <li>Negative on error.</li>
</ul> <h3>int rte_devargs_add (enum <b>rte_devtype</b> devtype, const char * devargs_str)</h3>
<p>Add a device to the user device list See <b>rte_devargs_parse()</b> for details.</p>

<p><b>Parameters</b></p>
<p><i>devtype</i> The type of the device.
<br/>
<i>devargs_str</i> The arguments as given by the user.</p>
<p><b>Returns</b></p> <ul> <li>0 on success</li> <li>A negative value on error</li>
</ul> <h3>int rte_devargs_remove (struct <b>rte_devargs</b> * devargs)</h3>
<p>Remove a device from the user device list. Its resources are freed. If the devargs cannot be found, nothing happens.</p>

<p><b>Parameters</b></p>
<p><i>devargs</i> The instance or a copy of devargs to remove.</p>
<p><b>Returns</b></p>
<p>0 on success. &lt;0 on error. &gt;0 if the devargs was not within the user device list.</p> <h3>unsigned int rte_devargs_type_count (enum <b>rte_devtype</b> devtype)</h3>
<p>Count the number of user devices of a specified type</p>

<p><b>Parameters</b></p>
<p><i>devtype</i> The type of the devices to counted.</p>
<p><b>Returns</b></p>
<p>The number of devices.</p> <h3>void rte_devargs_dump (FILE * f)</h3>
<p>This function dumps the list of user device and their arguments.</p>

<p><b>Parameters</b></p>
<p><i>f</i> A pointer to a file for output</p> <h3>struct <b>rte_devargs</b> * rte_devargs_next (const char * busname, const struct <b>rte_devargs</b> * start)</h3>
<p>Find next <b>rte_devargs</b> matching the provided bus name.</p>

<p><b>Parameters</b></p>
<p><i>busname</i> Limit the iteration to devargs related to buses matching this name. Will return any next <b>rte_devargs</b> if NULL.
<br/>
<i>start</i> Starting iteration point. The iteration will start at the first <b>rte_devargs</b> if NULL.</p>
<p><b>Returns</b></p>
<p>Next <b>rte_devargs</b> entry matching the requested bus, NULL if there is none.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
