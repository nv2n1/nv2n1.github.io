---
title: "libpfm_intel_icx_unc_m2pcie(3)"
name: "libpfm_intel_icx_unc_m2pcie"
section: "3"
letter: "l"
url: "/docs/linux/man/3-libpfm_intel_icx_unc_m2pcie/"
description: "libpfm_intel_icx_unc_m2pcie – support for Intel IcelakeX Server M2PCIE uncore PMU"
---

<p>libpfm_intel_icx_unc_m2pcie – support for Intel IcelakeX Server M2PCIE uncore PMU</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;perfmon/pfmlib.h&gt;
PMU name: icx_unc_m2pcie[0-2]
PMU desc: Intel IcelakeX M2PCIE uncore PMU</code></pre><h2>DESCRIPTION</h2>
<p>The library supports the Intel IcelakeX M2PCIE (Mesh to IIO) uncore PMU. Each M2PCIE PMU implements 4 generic counters.</p>
 <h2>MODIFIERS</h2>
<p>The following modifiers are supported on Intel IcelakeX M2PCIE uncore PMU:</p>
<dl> 
<dt><b>e</b></dt> 
<dd>Enable edge detection, i.e., count only when there is a state transition from no occurrence of the event to at least one occurrence. This modifier must be combined with a threshold modifier (t) with a value greater or equal to one. This is a boolean modifier.</dd> 
<dt><b>t</b></dt> 
<dd>Set the threshold value. When set to a non-zero value, the counter counts the number of M2PCIE clockticks in which the number of occurrences of the event is greater or equal to the threshold. This is an integer modifier with values in the range [0:255].</dd> 
<dt><b>i</b></dt> 
<dd>Invert the threshold (t) test from strictly greater than to less or equal to. This is a boolean modifier.  </dd>
</dl> <h2>AUTHORS</h2>
<pre>Stephane Eranian &lt;eranian@gmail.com&gt;</pre>
