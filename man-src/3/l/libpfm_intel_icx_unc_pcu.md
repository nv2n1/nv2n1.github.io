---
title: "libpfm_intel_icx_unc_pcu(3)"
name: "libpfm_intel_icx_unc_pcu"
section: "3"
letter: "l"
url: "/docs/linux/man/3-libpfm_intel_icx_unc_pcu/"
description: "libpfm_intel_icx_unc_pcu – support for Intel IcelakeX Server PCU uncore PMU"
---

<p>libpfm_intel_icx_unc_pcu – support for Intel IcelakeX Server PCU uncore PMU</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;perfmon/pfmlib.h&gt;
PMU name: icx_unc_pcu
PMU desc: Intel IcelakeX PCU uncore PMU</code></pre><h2>DESCRIPTION</h2>
<p>The library supports the Intel IcelakeX PCU (Power Control Unit) uncore PMU. There is one PCU per system. Each PCU PMU implements 4 generic counters.</p>
 <h2>MODIFIERS</h2>
<p>The following modifiers are supported on Intel IcelakeX PCU uncore PMU:</p>
<dl> 
<dt><b>e</b></dt> 
<dd>Enable edge detection, i.e., count only when there is a state transition from no occurrence of the event to at least one occurrence. This modifier must be combined with a threshold modifier (t) with a value greater or equal to one. This is a boolean modifier.</dd> 
<dt><b>t</b></dt> 
<dd>Set the threshold value. When set to a non-zero value, the counter counts the number of PCU clockticks in which the number of occurrences of the event is greater or equal to the threshold. This is an integer modifier with values in the range [0:63].</dd> 
<dt><b>i</b></dt> 
<dd>Invert the threshold (t) test from strictly greater than to less or equal to. This is a boolean modifier.</dd> 
<dt><b>occ_i</b></dt> 
<dd>Invert the threshold (t) for occupancy events <b>POWER_STATE_OCCUPANY</b> test from strictly greater than to less or equal to. This is a boolean modifier.</dd> 
<dt><b>occ_e</b></dt> 
<dd>Enable edge detection for occupancy events <b>POWER_STATE_OCCUPANCY</b>, i.e., count only when there is a state transition from no occurrence of the event to at least one occurrence. This modifier must be combined with a threshold modifier (t) with a value greater or equal to one. This is a boolean modifier.</dd>
</dl> <h2>AUTHORS</h2>
<pre>Stephane Eranian &lt;eranian@gmail.com&gt;</pre>
