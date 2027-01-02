---
title: "rtapi_delay_max(3)"
name: "rtapi_delay_max"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rtapi_delay_max/"
description: "rtapi_delay – Busy-loop for short delays"
---

<p>rtapi_delay – Busy-loop for short delays</p>
 <h2>SYNTAX</h2>
<p>void rtapi_delay(long int <i>nsec</i>)</p>
<p>void rtapi_delay_max()</p>
 <h2>ARGUMENTS</h2>
<dl> 
<dt><i>nsec</i></dt> 
<dd>The desired delay length in nanoseconds  </dd>
</dl> <h2>DESCRIPTION</h2>
<p><b>rtapi_delay</b> is a simple delay. It is intended only for short delays, since it simply loops, wasting CPU cycles.</p>
<p><b>rtapi_delay_max</b> returns the max delay permitted (usually approximately 1/4 of the clock period). Any call to <b>rtapi_delay</b> requesting a delay longer than the max will delay for the max time only.</p>
<p><b>rtapi_delay_max</b> should be called before using <b>rtapi_delay</b> to make sure the required delays can be achieved. The actual resolution of the delay may be as good as one nano-second, or as bad as a several microseconds.</p>
 <h2>REALTIME CONSIDERATIONS</h2>
<p>May be called from init/cleanup code, and from within realtime tasks.</p>
 <h2>RETURN VALUE</h2>
<p><b>rtapi_delay_max</b><b> returns the maximum delay permitted.</b></p>
 <h2>SEE ALSO</h2>
<p><b>rtapi_clock_set_period(3rtapi)</b></p>
