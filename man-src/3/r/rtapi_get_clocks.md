---
title: "rtapi_get_clocks(3)"
name: "rtapi_get_clocks"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rtapi_get_clocks/"
description: "rtapi_get_time – get the current time"
---

<p>rtapi_get_time – get the current time</p>
 <h2>SYNTAX</h2>
<p>long long rtapi_get_time()</p>
<p>long long rtapi_get_clocks()</p>
 <h2>DESCRIPTION</h2>
<p><b>rtapi_get_time</b> returns the current time in nanoseconds. Depending on the RTOS, this may be time since boot, or time since the clock period was set, or some other time. Its absolute value means nothing, but it is monotonically increasing and can be used to schedule future events, or to time the duration of some activity. Returns a 64 bit value. The resolution of the returned value may be as good as one nano-second, or as poor as several microseconds. May be called from init/cleanup code, and from within realtime tasks.</p>
<p><b>rtapi_get_clocks</b> returns the current time in CPU clocks. It is fast, since it just reads the TSC in the CPU instead of calling a kernel or RTOS function. Of course, times measured in CPU clocks are not as convenient, but for relative measurements this works fine. Its absolute value means nothing, but it is monotonically increasing and can be used to schedule future events, or to time the duration of some activity. (On SMP machines, the two TSC's may get out of sync, so if a task reads the TSC, gets swapped to the other CPU, and reads again, the value may decrease. RTAPI tries to force all RT tasks to run on one CPU.) Returns a 64 bit value. The resolution of the returned value is one CPU clock, which is usually a few nanoseconds to a fraction of a nanosecond.</p>
<p>Note that <i>long long</i> math may be poorly supported on some platforms, especially in kernel space. Also note that rtapi_print() will NOT print <i>long long</i>s. Most time measurements are relative, and should be done like this:</p>
<p>deltat = (long int)(end_time - start_time);</p><p>where end_time and start_time are longlong values returned from rtapi_get_time, and deltat is an ordinary long int (32 bits). This will work for times up to a second or so, depending on the CPU clock frequency. It is best used for millisecond and microsecond scale measurements though.</p> <h2>RETURN VALUE</h2>
<p>Returns the current time in nanoseconds or CPU clocks.</p> <h2>NOTES</h2>
<p>Certain versions of the Linux kernel provide a global variable <b>cpu_khz</b>. Computing</p>
<p>deltat = (end_clocks - start_clocks) / cpu_khz:</p><p>gives the duration measured in milliseconds. Computing</p><p>deltat = (end_clocks - start_clocks) * 1000000 / cpu_khz:</p><p>gives the duration measured in nanoseconds for deltas less than about 9 trillion clocks (e.g., 3000 seconds at 3 GHz).</p> <h2>REALTIME CONSIDERATIONS</h2>
<p>May be called from init/cleanup code and from within realtime tasks. Not available in non-realtime components.</p>
