---
title: "hal_exit(3)"
name: "hal_exit"
section: "3"
letter: "h"
url: "/docs/linux/man/3-hal_exit/"
description: "hal_exit – Shut down HAL"
---

<p>hal_exit – Shut down HAL</p>
 <h2>SYNTAX</h2>
<p>int hal_exit(int <i>comp_id</i>)</p>
 <h2>ARGUMENTS</h2>
<dl> 
<dt><i>comp_id</i></dt> 
<dd>A HAL component identifier returned by an earlier call to <b>hal_init</b>.  </dd>
</dl> <h2>DESCRIPTION</h2>
<p><b>hal_exit</b> shuts down and cleans up HAL and RTAPI. It must be called prior to exit by any module that called <b>hal_init</b>.</p>
 <h2>REALTIME CONSIDERATIONS</h2>
<p>Call only from within non-realtime or init/cleanup code, not from realtime tasks.</p>
 <h2>RETURN VALUE</h2>
<p>Returns a HAL status code.</p>
