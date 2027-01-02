---
title: "rtapi_gfp(3)"
name: "rtapi_gfp"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rtapi_gfp/"
description: "rtapi_gfp.h – RTAPI wrappers for linux kernel functionality"
---

<p>rtapi_gfp.h – RTAPI wrappers for linux kernel functionality</p>
 <h2>SYNTAX</h2>
<p>#include &lt;rtapi_gfp.h&gt;</p>
<p>enum rtapi_gfp_e;</p>
<p>RTAPI_GFP_xxx</p>
<p>typedef ... rtapi_gfp_t;</p>
 <h2>DESCRIPTION</h2>
<p>In kernel space, each rtapi_xxx or RTAPI_XXX identifier is mapped to the underlying kernel functionality, if available.</p>
<p>In userspace, or in kernels where the underlying functionality is not provided by a kernel, generally another implementation--possibly with reduced functionality--is provided. (For example, the userspace implementation for rtapi_device_register always succeeds)</p> <h2>REALTIME CONSIDERATIONS</h2>
<p>Typically, these functions may be called from realtime init/cleanup code.</p> <h2>RETURN VALUE</h2>
<p>As in Linux.</p>
