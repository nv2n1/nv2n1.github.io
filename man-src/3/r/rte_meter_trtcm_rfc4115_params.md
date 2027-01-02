---
title: "rte_meter_trtcm_rfc4115_params(3)"
name: "rte_meter_trtcm_rfc4115_params"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_meter_trtcm_rfc4115_params/"
description: "rte_meter_trtcm_rfc4115_params"
---

<p>rte_meter_trtcm_rfc4115_params</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_meter.h&gt;</code></pre><h3>Data Fields</h3><p>uint64_t cir uint64_t eir uint64_t cbs uint64_t ebs</p><h2>Detailed Description</h2>
<p>trTCM parameters per metered traffic flow. The CIR, EIR, CBS and EBS parameters only count bytes of IP packets and do not include link specific headers. The CBS and EBS need to be greater than zero if CIR and EIR are none-zero respectively.</p>
<p>Definition at line <b>61</b> of file <b>rte_meter.h</b>.</p> <h2>Field Documentation</h2> <h3>uint64_t cir</h3>
<p>Committed Information Rate (CIR). Measured in bytes per second.</p>
<p>Definition at line <b>62</b> of file <b>rte_meter.h</b>.</p> <h3>uint64_t eir</h3>
<p>Excess Information Rate (EIR). Measured in bytes per second.</p>
<p>Definition at line <b>63</b> of file <b>rte_meter.h</b>.</p> <h3>uint64_t cbs</h3>
<p>Committed Burst Size (CBS). Measured in bytes.</p>
<p>Definition at line <b>64</b> of file <b>rte_meter.h</b>.</p> <h3>uint64_t ebs</h3>
<p>Excess Burst Size (EBS). Measured in bytes.</p>
<p>Definition at line <b>65</b> of file <b>rte_meter.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
