---
title: "libpfm_intel_rapl(3)"
name: "libpfm_intel_rapl"
section: "3"
letter: "l"
url: "/docs/linux/man/3-libpfm_intel_rapl/"
description: "libpfm_intel_rapl – support for Intel RAPL PMU"
---

<p>libpfm_intel_rapl – support for Intel RAPL PMU</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;perfmon/pfmlib.h&gt;
PMU name: rapl
PMU desc: Intel RAPL (Intel SandyBridge, IvyBridge, Haswell)</code></pre><h2>DESCRIPTION</h2>
<p>The library supports the Intel Running Average Power Limit (RAPL) energy consumption counters. This is a socket-level set of counters which reports energy consumption in Joules. There are up to 3 counters each measuring only one event. The following events are defined:</p>
<dl> 
<dt><b>RAPL_ENERGY_CORES</b></dt> 
<dd>On all processors, the event reports the number of Joules consumed by all cores. <br/> On all processors,</dd> 
<dt><b>RAPL_ENERGYC_PKG</b></dt> 
<dd>On all processors, th event reports the number of Joules consumed by all the cores and Last Level cache (L3).</dd> 
<dt><b>RAPL_ENERGY_DRAM</b></dt> 
<dd>On server processors, the event reports the number of Joules consumed n by the DRAM controller. <p>By construction, the events are socket-level and can only be measured in system-wide mode. It is necessary and sufficient to measure only one CPU per socket to get meaningful results.</p>  </dd>
</dl> <h2>MODIFIERS</h2>
<p>The PMU does not support any modifiers.</p> <h2>AUTHORS</h2>
<pre>Stephane Eranian &lt;eranian@gmail.com&gt;</pre>
