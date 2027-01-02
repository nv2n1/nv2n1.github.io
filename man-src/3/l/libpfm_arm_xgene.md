---
title: "libpfm_arm_xgene(3)"
name: "libpfm_arm_xgene"
section: "3"
letter: "l"
url: "/docs/linux/man/3-libpfm_arm_xgene/"
description: "libpfm_arm_ac57 – support for Applied Micro X-Gene PMU"
---

<p>libpfm_arm_ac57 – support for Applied Micro X-Gene PMU</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;perfmon/pfmlib.h&gt;
PMU name: arm_xgene
PMU desc: Applied Micro X-Gene</code></pre><h2>DESCRIPTION</h2>
<p>The library supports the Applied Micro X-Gene PMU.</p>
<p>This PMU supports 6 counters and privilege levels filtering. It can operate in both 32 and 64 bit modes.</p>
 <h2>MODIFIERS</h2>
<p>The following modifiers are supported on Applied Micro X-Gene:</p>
<dl> 
<dt><b>u</b></dt> 
<dd>Measure at the user level. This corresponds to <b>PFM_PLM3</b>. This is a boolean modifier.</dd> 
<dt><b>k</b></dt> 
<dd>Measure at the kernel level. This corresponds to <b>PFM_PLM0</b>. This is a boolean modifier.</dd> 
<dt><b>hv</b></dt> 
<dd>Measure at the hypervisor level. This corresponds to <b>PFM_PLMH</b>. This is a boolean modifier.  </dd>
</dl> <h2>AUTHORS</h2>
<pre>Stephane Eranian &lt;eranian@gmail.com&gt;
William Cohen &lt;wcohen@redhat.com&gt;</pre>
