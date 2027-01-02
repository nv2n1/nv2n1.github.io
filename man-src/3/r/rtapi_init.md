---
title: "rtapi_init(3)"
name: "rtapi_init"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rtapi_init/"
description: "rtapi_init – Sets up RTAPI"
---

<p>rtapi_init – Sets up RTAPI</p>
 <h2>SYNTAX</h2>
<p> <br/> int rtapi_init(const char *<i>modname</i>)</p>
 <h2>ARGUMENTS</h2>
<dl> 
<dt><i>modname</i></dt> 
<dd>The name of this rtapi module  </dd>
</dl> <h2>DESCRIPTION</h2>
<p><b>rtapi_init</b> sets up the RTAPI. It must be called by any module that intends to use the API, before any other RTAPI calls.</p>
<p><i>modname</i> can optionally point to a string that identifies the module. The string will be truncated at <b>RTAPI_NAME_LEN</b> characters. If <i>modname</i> is <b>NULL</b>, the system will assign a name.</p>
 <h2>REALTIME CONSIDERATIONS</h2>
<p>Call only from within non-realtime or realtime init/cleanup code, not from relatime tasks.</p>
 <h2>RETURN VALUE</h2>
<p>On success, returns a positive integer module ID, which is used for subsequent calls to rtapi_xxx_new, rtapi_xxx_delete, and rtapi_exit. On failure, returns an RTAPI error code.</p>
