---
title: "hal_init(3)"
name: "hal_init"
section: "3"
letter: "h"
url: "/docs/linux/man/3-hal_init/"
description: "hal_init – Sets up HAL and RTAPI"
---

<p>hal_init – Sets up HAL and RTAPI</p>
 <h2>SYNTAX</h2>
<p> <br/> int hal_init(const char *<i>modname</i>)</p>
 <h2>ARGUMENTS</h2>
<dl> 
<dt><i>modname</i></dt> 
<dd>The name of this HAL module  </dd>
</dl> <h2>DESCRIPTION</h2>
<p><b>hal_init</b> sets up HAL and RTAPI. It must be called by any module that intends to use the API, before any other RTAPI calls.</p>
<p><i>modname</i> must point to a string that identifies the module. The string may be no longer than <b>HAL_NAME_LEN</b> characters.</p>
 <h2>REALTIME CONSIDERATIONS</h2>
<p>Call only from within non-realtime or init/cleanup code, not from realtime tasks.</p>
 <h2>RETURN VALUE</h2>
<p>On success, returns a positive integer module ID, which is used for subsequent calls to HAL and rtapi APIs. On failure, returns a HAL error code.</p>
