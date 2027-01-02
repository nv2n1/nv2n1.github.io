---
title: "libpfm_intel_x86_arch(3)"
name: "libpfm_intel_x86_arch"
section: "3"
letter: "l"
url: "/docs/linux/man/3-libpfm_intel_x86_arch/"
description: "libpfm_intel_x86_arch – support for Intel X86 architectural PMU"
---

<p>libpfm_intel_x86_arch – support for Intel X86 architectural PMU</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;perfmon/pfmlib.h&gt;
PMU name: ix86arch
PMU desc: Intel X86 architectural PMU</code></pre><h2>DESCRIPTION</h2>
<p>The library supports any processor implementing the Intel architectural PMU. This is a minimal PMU with a variable number of counters but predefined set of events. It is implemented in all recent processors starting with Intel Core Duo/Core Solo.</p>
<p>It acts as a default PMU support in case the library is run on a very recent processor for which the specific support has not yet been implemented.</p> <h2>MODIFIERS</h2>
<p>The following modifiers are supported on Intel architectural PMU:</p>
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
<dd>Measure on both threads at the same time assuming hyper-threading is enabled. This modifier requires at least version 3 of the architectural PMU. This is a boolean modifier.  </dd>
</dl> <h2>AUTHORS</h2>
<pre>Stephane Eranian &lt;eranian@gmail.com&gt;</pre>
