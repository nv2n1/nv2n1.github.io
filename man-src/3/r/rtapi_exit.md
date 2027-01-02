---
title: "rtapi_exit(3)"
name: "rtapi_exit"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rtapi_exit/"
description: "rtapi_exit – Shut down RTAPI"
---

<p>rtapi_exit – Shut down RTAPI</p>
 <h2>SYNTAX</h2>
<p> <br/> int rtapi_exit(int <i>module_id</i>)</p>
 <h2>ARGUMENTS</h2>
<dl> 
<dt><i>module_id</i></dt> 
<dd>An rtapi module identifier returned by an earlier call to <b>rtapi_init</b>.  </dd>
</dl> <h2>DESCRIPTION</h2>
<p><b>rtapi_exit</b> shuts down and cleans up the RTAPI. It must be called prior to exit by any module that called <b>rtapi_init</b>.</p>
 <h2>REALTIME CONSIDERATIONS</h2>
<p>Call only from within non-realtime or realtime init/cleanup code, not from realtime tasks.</p>
 <h2>RETURN VALUE</h2>
<p>Returns a RTAPI status code.</p>
