---
title: "libpfm_intel_wsm_unc(3)"
name: "libpfm_intel_wsm_unc"
section: "3"
letter: "l"
url: "/docs/linux/man/3-libpfm_intel_wsm_unc/"
description: "libpfm_intel_wsm_unc – The library supports the Intel Westmere uncore PMU as implemented by processors such as Intel Core i7, and Intel Core i5 (models 37, 44)."
---

<h2>NAME libpfm_intel_wsm_unc - support for Intel Westmere uncore PMU</h2> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;perfmon/pfmlib.h&gt;
PMU name: wsm_unc
PMU desc: Intel Westmere uncore</code></pre><h2>DESCRIPTION</h2>
<p>The library supports the Intel Westmere uncore PMU as implemented by processors such as Intel Core i7, and Intel Core i5 (models 37, 44).</p>
<p>The PMU is located at the socket-level and is therefore shared between the various cores. By construction it can only measure at all privilege levels.</p>
 <h2>MODIFIERS</h2>
<p>The following modifiers are supported on Intel Westmere processors:</p>
<dl> 
<dt><b>i</b></dt> 
<dd>Invert the meaning of the event. The counter will now count cycles in which the event is <b>not</b> occurring. This is a boolean modifier</dd> 
<dt><b>e</b></dt> 
<dd>Enable edge detection, i.e., count only when there is a state transition. This is a boolean modifier.</dd> 
<dt><b>c</b></dt> 
<dd>Set the counter mask value. The mask acts as a threshold. The counter will count the number of cycles in which the number of occurrences of the event is greater or equal to the threshold. This is an integer modifier with values in the range [0:255].</dd> 
<dt><b>o</b></dt> 
<dd>Causes the queue occupancy counter associated with the event to be cleared (zeroed). This is a boolean modifier.</dd>
</dl> <h2>AUTHORS</h2>
<pre>Stephane Eranian &lt;eranian@gmail.com&gt;</pre>
