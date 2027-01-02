---
title: "hal_get_lock(3)"
name: "hal_get_lock"
section: "3"
letter: "h"
url: "/docs/linux/man/3-hal_get_lock/"
description: "hal_set_lock, hal_get_lock – Set or get the HAL lock level"
---

<p>hal_set_lock, hal_get_lock – Set or get the HAL lock level</p>
 <h2>SYNTAX</h2>
<p>int hal_set_lock(unsigned char <i>lock_type</i>)</p>

<p>int hal_get_lock()</p>
 <h2>ARGUMENTS</h2>
<dl> 
<dt><i>lock_type</i></dt> 
<dd>The desired lock type, which may be a bitwise combination of: <b>HAL_LOCK_LOAD</b>, <b>HAL_LOCK_CONFIG</b>, <b>HAL_LOCK_PARAMS</b>, or <b>HAL_LOCK_PARAMS</b>. <b>HAL_LOCK_NONE</b> or 0 locks nothing, and <b>HAL_LOCK_ALL</b><b> locks everything.</b>  </dd>
</dl>  <h2>RETURN VALUE</h2>
<p><b>hal_set_lock</b> Returns a HAL status code. <b>hal_get_lock</b> returns the current HAL lock level or a HAL status code.</p>
