---
title: "libpfm_amd64_k8(3)"
name: "libpfm_amd64_k8"
section: "3"
letter: "l"
url: "/docs/linux/man/3-libpfm_amd64_k8/"
description: "libpfm_amd64_k8 – support for AMD64 K8 processors"
---

<p>libpfm_amd64_k8 – support for AMD64 K8 processors</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;perfmon/pfmlib.h&gt;
PMU name: amd64_k8_revb, amd64_k8_revc, amd64_k8_revd, amd64_k8_reve, amd64_k8_revf, amd64_k8_revg
PMU desc: AMD64 K8 RevB, AMD64 K8 RevC, AMD64 K8 RevD, AMD64 K8 RevE, AMD64 K8 RevF, AMD64 K8 RevG</code></pre><h2>DESCRIPTION</h2>
<p>The library supports AMD K8 processors in both 32 and 64-bit modes. They correspond to processor family 15.</p>
 <h2>MODIFIERS</h2>
<p>The following modifiers are supported on AMD64 K8 processors:</p>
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
</dl> <h2>AUTHORS</h2>
<pre>Stephane Eranian &lt;eranian@gmail.com&gt;
Robert Richter &lt;robert.richter@amd.com&gt;</pre>
