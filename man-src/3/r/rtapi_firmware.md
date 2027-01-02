---
title: "rtapi_firmware(3)"
name: "rtapi_firmware"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rtapi_firmware/"
description: "rtapi_firmware.h – RTAPI wrappers for linux kernel functionality"
---

<p>rtapi_firmware.h – RTAPI wrappers for linux kernel functionality</p>
 <h2>SYNTAX</h2>
<p>#include &lt;rtapi_firmware.h&gt;</p>
<p>struct rtapi_firmware;</p>
<p>int rtapi_request_firmware(const struct rtapi_firmware **fw, <br/> const char *name, struct rtapi_device *device);</p>
<p>void rtapi_release_firmware(const struct rtapi_firmware *fw);</p>

 <h2>DESCRIPTION</h2>
<p>In kernel space, each rtapi_xxx or RTAPI_XXX identifier is mapped to the underlying kernel functionality, if available.</p>
<p>In userspace, or in kernels where the underlying functionality is not provided by a kernel, generally another implementation--possibly with reduced functionality--is provided. (For example, the userspace implementation for rtapi_device_register always succeeds)</p> <h2>REALTIME CONSIDERATIONS</h2>
<p>Typically, these functions may be called from realtime init/cleanup code.</p> <h2>RETURN VALUE</h2>
<p>As in Linux.</p>
