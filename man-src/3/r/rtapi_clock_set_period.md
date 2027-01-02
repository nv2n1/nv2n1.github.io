---
title: "rtapi_clock_set_period(3)"
name: "rtapi_clock_set_period"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rtapi_clock_set_period/"
description: "rtapi_clock_set_period – set the basic time interval for realtime tasks"
---

<p>rtapi_clock_set_period – set the basic time interval for realtime tasks</p>
 <h2>SYNTAX</h2>
<p> <br/> rtapi_clock_set_period(long int <i>nsec</i>)</p>
 <h2>ARGUMENTS</h2>
<dl> 
<dt><i>nsec</i><b></b></dt> 
<dd>The desired basic time interval for realtime tasks.  </dd>
</dl> <h2>DESCRIPTION</h2>
<p><b>rtapi_clock_set_period</b> sets the basic time interval for realtime tasks. All periodic tasks will run at an integer multiple of this period. The first call to <b>rtapi_clock_set_period</b> with <i>nsec</i> greater than zero will start the clock, using <i>nsec</i> as the clock period in nano-seconds. Due to hardware and RTOS limitations, the actual period may not be exactly what was requested. On success, the function will return the actual clock period if it is available, otherwise it returns the requested period. If the requested period is outside the limits imposed by the hardware or RTOS, it returns <b>-EINVAL</b> and does not start the clock. Once the clock is started, subsequent calls with non-zero <i>nsec</i> return <b>-EINVAL</b> and have no effect. Calling <b>rtapi_clock_set_period</b> with <i>nsec</i> set to zero queries the clock, returning the current clock period, or zero if the clock has not yet been started.</p>
 <h2>REALTIME CONSIDERATIONS</h2>
<p>Call only from within init/cleanup code, not from realtime tasks. This function is not available from non-realtime code.</p>
 <h2>RETURN VALUE</h2>
<p>The actual period provided by the RTOS, which may be different than the requested period, or a RTAPI status code.</p>
