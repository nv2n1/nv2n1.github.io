---
title: "rtapi_slab(3)"
name: "rtapi_slab"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rtapi_slab/"
description: "rtapi_slab.h – RTAPI wrappers for linux kernel functionality"
---

<p>rtapi_slab.h – RTAPI wrappers for linux kernel functionality</p>
 <h2>SYNTAX</h2>
<p>#include &lt;rtapi_slab.h&gt;</p>
<p>void *rtapi_kmalloc(size_t size, gfp_t g);</p>
<p>void *rtapi_kzalloc(size_t size, gfp_t g);</p>
<p>void *rtapi_krealloc(size_t size, gfp_t g);</p>
<p>void rtapi_kfree(void *);</p> <h2>DESCRIPTION</h2>
<p>In kernel space, each rtapi_xxx or RTAPI_XXX identifier is mapped to the underlying kernel functionality, if available.</p>
<p>In userspace, or in kernels where the underlying functionality is not provided by a kernel, generally another implementation--possibly with reduced functionality--is provided. (For example, the userspace implementation for rtapi_device_register always succeeds)</p> <h2>REALTIME CONSIDERATIONS</h2>
<p>Call only from within init/cleanup code, not from realtime tasks. This function is not available from non-realtime code.</p> <h2>RETURN VALUE</h2>
<p>As in Linux.</p>
