---
title: "ionic_dv_pd_set_rqcmb(3)"
name: "ionic_dv_pd_set_rqcmb"
section: "3"
letter: "i"
url: "/docs/linux/man/3-ionic_dv_pd_set_rqcmb/"
description: "ionic_dv_pd_set_rqcmb – Specify receive queue preference for controller memory bar"
---

<p>ionic_dv_pd_set_rqcmb – Specify receive queue preference for controller memory bar</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include <b>&lt;infiniband/ionic_dv.h&gt;</b>
int ionic_dv_pd_set_rqcmb(<b>struct</b> ibv_pd *ibpd, bool enable, bool expdb,
                           bool require);
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p><b>ionic_dv_pd_set_rqcmb()</b> configures the controller memory bar (CMB) preferences for receive queues created under the protection domain <i>ibpd</i>. Receive queues created after this call will use the CMB according to the specified preferences.</p>
<p>When CMB is enabled, the receive queue ring buffer is placed in device memory (the controller memory bar) instead of host memory, which can reduce doorbell latency.</p>
<p>Express doorbell (expdb) is an additional optimization that further reduces doorbell overhead when the receive queue is placed in CMB.</p>
<p>The <i>require</i> flag controls whether creation should fail if the requested CMB preferences cannot be met. When <i>require</i> is false, the driver will fall back to host memory if CMB is unavailable.</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>ibpd</i></dt> 
<dd>The protection domain to configure. Must be an ionic protection domain.</dd> 
<dt><i>enable</i></dt> 
<dd>Allow the use of the controller memory bar for receive queues.</dd> 
<dt><i>expdb</i></dt> 
<dd>Allow the use of express doorbell optimizations. Only meaningful when <i>enable</i> is true.</dd> 
<dt><i>require</i></dt> 
<dd>Require that the CMB preferences are met. If true and the preferences cannot be satisfied, queue creation will fail instead of falling back to host memory. Only meaningful when <i>enable</i> is true.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns 0 on success, or a positive errno value on failure:</p>
<dl> 
<dt><i>EPERM</i></dt> 
<dd><i>ibpd</i> is not an ionic protection domain.</dd> 
<dt><i>EINVAL</i></dt> 
<dd><i>require</i> is true with <i>expdb</i> true, but the device does not support express doorbell for receive queues.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-ionicdv/">ionicdv</a></b>(7), <b>ionic_dv_pd_set_sqcmb</b>(3), <b>ionic_dv_pd_set_udma_mask</b>(3)</p> <h2>AUTHORS</h2>
<p>Advanced Micro Devices, Inc.</p>
