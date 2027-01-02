---
title: "libpfm_arm_ac15(3)"
name: "libpfm_arm_ac15"
section: "3"
letter: "l"
url: "/docs/linux/man/3-libpfm_arm_ac15/"
description: "libpfm_arm_ac15 – support for Arm Cortex A15 PMU"
---

<p>libpfm_arm_ac15 – support for Arm Cortex A15 PMU</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;perfmon/pfmlib.h&gt;
PMU name: arm_ac15
PMU desc: ARM Cortex A15</code></pre><h2>DESCRIPTION</h2>
<p>The library supports the ARM Cortex A15 core PMU.</p>
<p>This PMU supports 6 counters and privilege levels filtering.</p>
 <h2>MODIFIERS</h2>
<p>The following modifiers are supported on ARM Cortex A15:</p>
<dl> 
<dt><b>u</b></dt> 
<dd>Measure at the user level. This corresponds to <b>PFM_PLM3</b>. This is a boolean modifier.</dd> 
<dt><b>k</b></dt> 
<dd>Measure at the kernel level. This corresponds to <b>PFM_PLM0</b>. This is a boolean modifier.</dd> 
<dt><b>hv</b></dt> 
<dd>Measure at the hypervisor level. This corresponds to <b>PFM_PLMH</b>. This is a boolean modifier.  </dd>
</dl> <h2>AUTHORS</h2>
<pre>Stephane Eranian &lt;eranian@gmail.com&gt;</pre>
