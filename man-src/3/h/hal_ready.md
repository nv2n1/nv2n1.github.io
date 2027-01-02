---
title: "hal_ready(3)"
name: "hal_ready"
section: "3"
letter: "h"
url: "/docs/linux/man/3-hal_ready/"
description: "hal_ready – indicates that this component is ready"
---

<p>hal_ready – indicates that this component is ready</p>
 <h2>SYNTAX</h2>
<p> <br/> hal_ready(int <i>comp_id</i>)</p>
 <h2>ARGUMENTS</h2>
<dl> 
<dt><i>comp_id</i></dt> 
<dd>A HAL component identifier returned by an earlier call to <b>hal_init</b>.  </dd>
</dl> <h2>DESCRIPTION</h2>
<p><b>hal_ready</b> indicates that this component is ready (has created all its pins, parameters, and functions). This must be called in any realtime HAL component before its <b>rtapi_app_init</b> exits, and in any non-realtime component before it enters its main loop.</p>
 <h2>RETURN VALUE</h2>
<p>Returns a HAL status code.</p>
