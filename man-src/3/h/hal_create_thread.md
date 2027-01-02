---
title: "hal_create_thread(3)"
name: "hal_create_thread"
section: "3"
letter: "h"
url: "/docs/linux/man/3-hal_create_thread/"
description: "hal_create_thread – Create a HAL thread"
---

<p>hal_create_thread – Create a HAL thread</p>
 <h2>SYNTAX</h2>
<p>int hal_create_thread(const char *<i>name</i>, unsigned long <i>period</i>, int <i>uses_fp</i>)</p>

<p>int hal_thread_delete(const char *<i>name</i>)</p>
 <h2>ARGUMENTS</h2>
<dl> 
<dt><i>name</i></dt> 
<dd>The name of the thread  </dd> 
<dt><i>period</i></dt> 
<dd>The interval, in nanoseconds, between iterations of the thread  </dd> 
<dt><i>uses_fp</i></dt> 
<dd>Must be nonzero if a function which uses floating-point will be attached to this thread.  </dd>
</dl> <h2>DESCRIPTION</h2>
<p><b>hal_create_thread</b> establishes a realtime thread that will execute one or more HAL functions periodically.</p>
<p>All thread periods are rounded to integer multiples of the hardware timer period, and the timer period is based on the first thread created. Threads must be created in order, from the fastest to the slowest. HAL assigns decreasing priorities to threads that are created later, so creating them from fastest to slowest results in rate monotonic priority scheduling.</p>
<p><b>hal_delete_thread</b> deletes a previously created thread.</p>
 <h2>REALTIME CONSIDERATIONS</h2>
<p>Call only from realtime init code, not from other realtime or non-realtime code.</p>
 <h2>RETURN VALUE</h2>
<p>Returns a HAL status code.</p>
 <h2>SEE ALSO</h2>
<p><b>hal_export_funct(3hal)</b></p>
