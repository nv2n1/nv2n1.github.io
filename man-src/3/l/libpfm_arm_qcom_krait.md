---
title: "libpfm_arm_qcom_krait(3)"
name: "libpfm_arm_qcom_krait"
section: "3"
letter: "l"
url: "/docs/linux/man/3-libpfm_arm_qcom_krait/"
description: "libpfm_arm_ac15 – support for Qualcomm Krait PMU"
---

<p>libpfm_arm_ac15 – support for Qualcomm Krait PMU</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;perfmon/pfmlib.h&gt;
PMU name: qcom_krait
PMU desc: Qualcomm Krait</code></pre><h2>DESCRIPTION</h2>
<p>The library supports the Qualcomm Krait core PMU.</p>
<p>This PMU supports 5 counters and privilege levels filtering.</p>
 <h2>MODIFIERS</h2>
<p>The following modifiers are supported on this PMU:</p>
<dl> 
<dt><b>u</b></dt> 
<dd>Measure at the user level. This corresponds to <b>PFM_PLM3</b>. This is a boolean modifier.</dd> 
<dt><b>k</b></dt> 
<dd>Measure at the kernel level. This corresponds to <b>PFM_PLM0</b>. This is a boolean modifier.</dd> 
<dt><b>hv</b></dt> 
<dd>Measure at the hypervisor level. This corresponds to <b>PFM_PLMH</b>. This is a boolean modifier.  </dd>
</dl> <h2>AUTHORS</h2>
<pre>Stephane Eranian &lt;eranian@gmail.com&gt;</pre>
