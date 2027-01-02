---
title: "libpfm_intel_knc(3)"
name: "libpfm_intel_knc"
section: "3"
letter: "l"
url: "/docs/linux/man/3-libpfm_intel_knc/"
description: "libpfm_intel_knc – support for Intel Knights Corner"
---

<p>libpfm_intel_knc – support for Intel Knights Corner</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;perfmon/pfmlib.h&gt;
PMU name: knc
PMU desc: Intel Knights Corner</code></pre><h2>DESCRIPTION</h2>
<p>The library supports Intel Knights Corner processors.</p>
 <h2>MODIFIERS</h2>
<p>The following modifiers are supported on Intel Knights Corner processors:</p>
<dl> 
<dt><b>u</b></dt> 
<dd>Measure at user level which includes privilege levels 1, 2, 3. This corresponds to <b>PFM_PLM3</b>. This is a boolean modifier.</dd> 
<dt><b>k</b></dt> 
<dd>Measure at kernel level which includes privilege level 0. This corresponds to <b>PFM_PLM0</b>. This is a boolean modifier.</dd> 
<dt><b>i</b></dt> 
<dd>Invert the meaning of the event. The counter will now count cycles in which the event is <b>not</b> occurring. This is a boolean modifier</dd> 
<dt><b>e</b></dt> 
<dd>Enable edge detection, i.e., count only when there is a state transition. This is a boolean modifier.</dd> 
<dt><b>c</b></dt> 
<dd>Set the counter mask value. The mask acts as a threshold. The counter will count the number of cycles in which the number of occurrences of the event is greater or equal to the threshold. This is an integer modifier with values in the range [0:255].</dd> 
<dt><b>t</b></dt> 
<dd>Measure on all threads at the same time assuming hyper-threading is enabled. This is a boolean modifier.</dd>
</dl> <h2>AUTHORS</h2>
<pre>Stephane Eranian &lt;eranian@gmail.com&gt;</pre>
