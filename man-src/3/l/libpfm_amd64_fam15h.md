---
title: "libpfm_amd64_fam15h(3)"
name: "libpfm_amd64_fam15h"
section: "3"
letter: "l"
url: "/docs/linux/man/3-libpfm_amd64_fam15h/"
description: "libpfm_amd64_fam15h – support for AMD64 Family 15h processors"
---

<p>libpfm_amd64_fam15h – support for AMD64 Family 15h processors</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;perfmon/pfmlib.h&gt;
PMU name: amd64_fam15h_interlagos
PMU desc: AMD64 Fam15h Interlagos
PMU name: amd64_fam15h_nb
PMU desc: AMD64 Fam15h Northbridge</code></pre><h2>DESCRIPTION</h2>
<p>The library supports AMD Family 15h processors core PMU in both 32 and 64-bit modes. The uncore (NorthBridge) PMU is also supported as a separate PMU model.</p>
 <h2>MODIFIERS</h2>
<p>The following modifiers are supported on AMD64 Family 15h core PMU:</p>
<dl> 
<dt><b>u</b></dt> 
<dd>Measure at user level which includes privilege levels 1, 2, 3. This corresponds to <b>PFM_PLM3</b>. This is a boolean modifier.</dd> 
<dt><b>k</b></dt> 
<dd>Measure at kernel level which includes privilege level 0. This corresponds to <b>PFM_PLM0</b>. This is a boolean modifier.</dd> 
<dt><b>h</b></dt> 
<dd>Measure at while executing in host mode (when using virtualization). This corresponds to <b>PFM_PLMH</b>. This modifier is available starting with Fam10h. This is a boolean modifier.</dd> 
<dt><b>g</b></dt> 
<dd>Measure at while executing in guest mode (when using virtualization). This modifier is available starting with Fam10h. This is a boolean modifier.</dd> 
<dt><b>i</b></dt> 
<dd>Invert the meaning of the event. The counter will now count cycles in which the event is <b>not</b> occurring. This is a boolean modifier</dd> 
<dt><b>e</b></dt> 
<dd>Enable edge detection, i.e., count only when there is a state transition. This is a boolean modifier.</dd> 
<dt><b>c</b></dt> 
<dd>Set the counter mask value. The mask acts as a threshold. The counter will count the number of cycles in which the number of occurrences of the event is greater or equal to the threshold. This is an integer modifier with values in the range [0:255].</dd> 
<dt>The uncore (NorthBridge) PMU <b>does not support</b> any modifiers.</dt> 

</dl> <h2>AUTHORS</h2>
<pre>Stephane Eranian &lt;eranian@gmail.com&gt;
Robert Richter &lt;robert.richter@amd.com&gt;</pre>
