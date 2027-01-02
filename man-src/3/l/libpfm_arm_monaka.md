---
title: "libpfm_arm_monaka(3)"
name: "libpfm_arm_monaka"
section: "3"
letter: "l"
url: "/docs/linux/man/3-libpfm_arm_monaka/"
description: "libpfm_arm_monaka – support for Fujitsu FUJITSU-MONAKA PMU"
---

<p>libpfm_arm_monaka – support for Fujitsu FUJITSU-MONAKA PMU</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;perfmon/pfmlib.h&gt;
PMU name: arm_monaka
PMU desc: Fujitsu FUJITSU-MONAKA</code></pre><h2>DESCRIPTION</h2>
<p>The library supports the Fujitsu FUJITSU-MONAKA core PMU.</p>
<p>This PMU supports 8 counters and privilege levels filtering. It can operate in 64 bit mode only.</p>
 <h2>MODIFIERS</h2>
<p>The following modifiers are supported on Fujitsu FUJITSU-MONAKA:</p>
<dl> 
<dt><b>u</b></dt> 
<dd>Measure at the user level. This corresponds to <b>PFM_PLM3</b>. This is a boolean modifier.</dd> 
<dt><b>k</b></dt> 
<dd>Measure at the kernel level. This corresponds to <b>PFM_PLM0</b>. This is a boolean modifier.</dd> 
<dt><b>hv</b></dt> 
<dd>Measure at the hypervisor level. This corresponds to <b>PFM_PLMH</b>. This is a boolean modifier.  </dd>
</dl> <h2>AUTHORS</h2>
<pre>Stephane Eranian &lt;eranian@gmail.com&gt;</pre>
