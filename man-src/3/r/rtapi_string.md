---
title: "rtapi_string(3)"
name: "rtapi_string"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rtapi_string/"
description: "rtapi_string.h – RTAPI wrappers for linux kernel functionality"
---

<p>rtapi_string.h – RTAPI wrappers for linux kernel functionality</p>
 <h2>SYNTAX</h2>
<p>#include &lt;rtapi_string.h&gt;</p>
<p>char **rtapi_argv_split(rtapi_gfp_t g, const char *argstr, int *argc);</p>
<p>void rtapi_argv_free(char **argv);</p>
<p>char *rtapi_kstrdup(const char *s, rtapi_gfp_t t);</p> <h2>DESCRIPTION</h2>
<p>In kernel space, each rtapi_xxx or RTAPI_XXX identifier is mapped to the underlying kernel functionality, if available.</p>
<p>In userspace, or in kernels where the underlying functionality is not provided by a kernel, generally another implementation--possibly with reduced functionality--is provided. (For example, the userspace implementation for rtapi_device_register always succeeds)</p> <h2>REALTIME CONSIDERATIONS</h2>
<p>Call only from within init/cleanup code, not from realtime tasks. This function is not available from non-realtime code.</p> <h2>RETURN VALUE</h2>
<p>As in Linux.</p>
