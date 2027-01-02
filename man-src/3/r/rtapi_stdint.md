---
title: "rtapi_stdint(3)"
name: "rtapi_stdint"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rtapi_stdint/"
description: "rtapi_stdint.h – RTAPI wrappers for linux kernel functionality"
---

<p>rtapi_stdint.h – RTAPI wrappers for linux kernel functionality</p>
 <h2>SYNTAX</h2>
<p>#include &lt;rtapi_stdint.h&gt;</p>
<p>typedef ... rtapi_s8;</p>
<p>typedef ... rtapi_s16;</p>
<p>typedef ... rtapi_s32;</p>
<p>typedef ... rtapi_s64;</p>
<p>typedef ... rtapi_intptr_t;</p>
<p>typedef ... rtapi_u8;</p>
<p>typedef ... rtapi_u16;</p>
<p>typedef ... rtapi_u32;</p>
<p>typedef ... rtapi_u64;</p>
<p>typedef ... rtapi_uintptr_t;</p>
<p>#define RTAPI_INT<i>xx</i>_MIN ...</p>
<p>#define RTAPI_INT<i>xx</i>_MAX ...</p>
<p>#define RTAPI_UINT<i>xx</i>_MAX ...</p> <h2>DESCRIPTION</h2>
<p>In kernel space, each rtapi_xxx or RTAPI_XXX identifier is mapped to the underlying kernel functionality, if available.</p>
<p>In userspace, or in kernels where the underlying functionality is not provided by a kernel, generally another implementation--possibly with reduced functionality--is provided. (For example, the userspace implementation for rtapi_device_register always succeeds)</p> <h2>REALTIME CONSIDERATIONS</h2>
<p>None.</p> <h2>RETURN VALUE</h2>
<p>As in Linux.</p>
