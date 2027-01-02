---
title: "rtapi_prio_next_higher(3)"
name: "rtapi_prio_next_higher"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rtapi_prio_next_higher/"
description: "rtapi_prio – thread priority functions"
---

<p>rtapi_prio – thread priority functions</p>
 <h2>SYNTAX</h2>
<p>int rtapi_prio_highest()</p>
<p>int rtapi_prio_lowest()</p>
<p>int rtapi_prio_next_higher(int <i>prio</i>)</p>
<p>int rtapi_prio_next_lower(int <i>prio</i>)</p>
 <h2>ARGUMENTS</h2>
<dl> 
<dt><i>prio</i></dt> 
<dd>A value returned by a prior <b>rtapi_prio_xxx</b> call  </dd>
</dl> <h2>DESCRIPTION</h2>
<p>The <b>rtapi_prio_xxxx</b> functions provide a portable way to set task priority. The mapping of actual priority to priority number depends on the RTOS. Priorities range from <b>rtapi_prio_lowest</b> to <b>rtapi_prio_highest</b>, inclusive. To use this API, use one of two methods:</p>

<dl> 
<dt>1)</dt> 
<dd>Set your lowest priority task to <b>rtapi_prio_lowest</b>, and for each task of the next lowest priority, set their priorities to <b>rtapi_prio_next_higher(previous)</b>.  </dd> 
<dt>2)</dt> 
<dd>Set your highest priority task to <b>rtapi_prio_highest</b>, and for each task of the next highest priority, set their priorities to <b>rtapi_prio_next_lower(previous)</b>.  </dd>
</dl>
<p>N.B. A high priority task will preempt or interrupt a lower priority task. Linux is always the lowest priority!</p>
 <h2>REALTIME CONSIDERATIONS</h2>
<p>Call these functions only from within init/cleanup code, not from realtime tasks.</p>
 <h2>RETURN VALUE</h2>
<p>Returns an opaque real-time priority number.</p>
 <h2>SEE ALSO</h2>
<p><b>rtapi_task_new(3rtapi)</b></p>
