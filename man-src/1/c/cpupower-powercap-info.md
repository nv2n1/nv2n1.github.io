---
title: "cpupower-powercap-info(1)"
name: "cpupower-powercap-info"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cpupower-powercap-info/"
description: "cpupower-powercap-info – Shows powercapping related kernel and hardware configurations"
---

<p>cpupower-powercap-info – Shows powercapping related kernel and hardware configurations</p> <h2>SYNOPSIS</h2>
<pre><code>cpupower powercap-info</code></pre><h2>DESCRIPTION</h2>
<p><b>cpupower powercap-info </b> shows kernel powercapping subsystem information. This needs hardware support and a loaded powercapping driver (at this time only intel_rapl driver exits) exporting hardware values userspace via sysfs.</p>
<p>Some options are platform wide, some affect single cores. By default values of core zero are displayed only. cpupower --cpu all cpuinfo will show the settings of all cores, see <a href="/docs/linux/man/1-cpupower/">cpupower</a>(1) how to choose specific cores.</p>
 <h2>DOCUMENTATION</h2>
<p>kernel sources: Documentation/power/powercap/powercap.rst</p>

 <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-cpupower/">cpupower</a>(1)</p>
