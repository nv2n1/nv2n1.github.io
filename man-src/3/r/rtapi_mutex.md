---
title: "rtapi_mutex(3)"
name: "rtapi_mutex"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rtapi_mutex/"
description: "rtapi_mutex – Mutex-related functions"
---

<p>rtapi_mutex – Mutex-related functions</p>
 <h2>SYNTAX</h2>
<p><b>#include &lt;rtapi_mutex.h&gt;</b></p>
<p><b>int rtapi_mutex_try(unsigned long *</b><i>mutex</i><b>);</b> <br/> <b>int rtapi_mutex_get(unsigned long *</b><i>mutex</i><b>);</b> <br/> <b>int rtapi_mutex_give(unsigned long *</b><i>mutex</i><b>);</b></p>
 <h2>ARGUMENTS</h2>
<dl> 
<dt><i>mutex</i></dt> 
<dd>A pointer to the mutex.  </dd>
</dl> <h2>DESCRIPTION</h2>
<p><b>rtapi_mutex_try</b> makes a non-blocking attempt to get the mutex. If the mutex is available, it returns 0, and the mutex is no longer available. Otherwise, it returns a nonzero value.</p>
<p><b>rtapi_mutex_get</b> blocks until the mutex is available.</p>
<p><b>rtapi_mutex_give</b> releases a mutex acquired by <b>rtapi_mutex_try</b> or <b>rtapi_mutex_get</b>.</p>
 <h2>REALTIME CONSIDERATIONS</h2>
<p><b>rtapi_mutex_give</b> and <b>rtapi_mutex_try</b> may be used from non-realtime, init/cleanup, and realtime code.</p>
<p><b>rtapi_mutex_get</b> may not be used from realtime code.</p>
 <h2>RETURN VALUE</h2>
<p><b>rtapi_mutex_try</b> returns 0 for if the mutex was claimed, and nonzero otherwise.</p>
<p><b>rtapi_mutex_get</b> and <b>rtapi_mutex_gif</b> have no return value.</p>
