---
title: "rtapi_is(3)"
name: "rtapi_is"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rtapi_is/"
description: "rtapi_is – details of rtapi configuration"
---

<p>rtapi_is – details of rtapi configuration</p>
 <h2>SYNTAX</h2>
<p>int rtapi_is_kernelspace()</p>
<p>int rtapi_is_realtime()</p>
 <h2>DESCRIPTION</h2>
<p><b>rtapi_is_kernelspace()</b> returns nonzero when rtapi modules run in kernel space (e.g., under RTAI) and zero when they run in userspace (e.g., under uspace).</p>
<p><b>rtapi_is_realtime()</b> returns nonzero when capable of running with realtime guarantees. For rtai, this always returns nonzero (but actually loading realtime modules will fail if not running under the appropriate kernel). For uspace, this returns nonzero when the running kernel indicates it is capable of realtime performance. If <b>rtapi_app</b> is not setuid root, this returns nonzero even though <b>rtapi_app</b> will not be able to obtain realtime scheduling or hardware access, so e.g., attempting to <b>loadrt</b> a hardware driver will fail.</p>
 <h2>REALTIME CONSIDERATIONS</h2>
<p>May be called from non-realtime or from realtime setup code. <b>rtapi_is_realtime()</b> may perform filesystem I/O.</p>
 <h2>RETURN VALUE</h2>
<p>Zero for false, nonzero for true.</p>
