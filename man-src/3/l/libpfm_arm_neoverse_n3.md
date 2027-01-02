---
title: "libpfm_arm_neoverse_n3(3)"
name: "libpfm_arm_neoverse_n3"
section: "3"
letter: "l"
url: "/docs/linux/man/3-libpfm_arm_neoverse_n3/"
description: "libpfm_arm_neoverse_n3 – support for ARM Neoverse N2 core PMU"
---

<p>libpfm_arm_neoverse_n3 – support for ARM Neoverse N2 core PMU</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;perfmon/pfmlib.h&gt;
PMU name: arm_n3
PMU desc: ARM Neoverse N2</code></pre><h2>DESCRIPTION</h2>
<p>The library supports the ARM Neoverse N2 core PMU.</p>
<p>This PMU supports 6 or 20 64-bit counters and privilege levels filtering. It can operate in both 32 and 64 bit modes.</p>
 <h2>MODIFIERS</h2>
<p>The following modifiers are supported on ARM Neoverse N3:</p>
<dl> 
<dt><b>u</b></dt> 
<dd>Measure at the user level. This corresponds to <b>PFM_PLM3</b>. This is a boolean modifier.</dd> 
<dt><b>k</b></dt> 
<dd>Measure at the kernel level. This corresponds to <b>PFM_PLM0</b>. This is a boolean modifier.</dd> 
<dt><b>hv</b></dt> 
<dd>Measure at the hypervisor level. This corresponds to <b>PFM_PLMH</b>. This is a boolean modifier.  </dd>
</dl> <h2>AUTHORS</h2>
<pre>Stephane Eranian &lt;eranian@gmail.com&gt;</pre>
