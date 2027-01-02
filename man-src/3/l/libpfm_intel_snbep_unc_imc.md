---
title: "libpfm_intel_snbep_unc_imc(3)"
name: "libpfm_intel_snbep_unc_imc"
section: "3"
letter: "l"
url: "/docs/linux/man/3-libpfm_intel_snbep_unc_imc/"
description: "libpfm_intel_snbep_unc_imc – support for Intel Sandy Bridge-EP Integrated Memory Controller (IMC) uncore PMU"
---

<p>libpfm_intel_snbep_unc_imc – support for Intel Sandy Bridge-EP Integrated Memory Controller (IMC) uncore PMU</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;perfmon/pfmlib.h&gt;
PMU name: snbep_unc_imc[0-3]
PMU desc: Intel Sandy Bridge-EP IMC uncore PMU</code></pre><h2>DESCRIPTION</h2>
<p>The library supports the Intel Sandy Bridge Integrated Memory Controller (IMC) uncore PMU. This PMU model only exists on Sandy Bridge model 45. There are four IMC PMUs per socket.</p>
 <h2>MODIFIERS</h2>
<p>The following modifiers are supported on Intel Sandy Bridge C-Box uncore PMU:</p>
<dl> 
<dt><b>i</b></dt> 
<dd>Invert the meaning of the event. The counter will now count IMC cycles in which the event is <b>not</b> occurring. This is a boolean modifier</dd> 
<dt><b>e</b></dt> 
<dd>Enable edge detection, i.e., count only when there is a state transition from no occurrence of the event to at least one occurrence. This modifier must be combined with a threshold modifier (t) with a value greater or equal to one. This is a boolean modifier.</dd> 
<dt><b>t</b></dt> 
<dd>Set the threshold value. When set to a non-zero value, the counter counts the number of IMC cycles in which the number of occurrences of the event is greater or equal to the threshold. This is an integer modifier with values in the range [0:255].  </dd>
</dl> <h2>AUTHORS</h2>
<pre>Stephane Eranian &lt;eranian@gmail.com&gt;</pre>
