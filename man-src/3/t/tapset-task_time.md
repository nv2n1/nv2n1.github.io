---
title: "tapset::task_time(3)"
name: "tapset-task_time"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tapset-task_time/"
description: "tapset::task_time – systemtap task_time tapset"
---

<p>tapset::task_time – systemtap task_time tapset</p>
 <h2>DESCRIPTION</h2><p> Task time query and utility functions provide information about <br/> the time resource usage of the current task. These functions provide <br/> information about the user time and system time of the current <br/> task. And provide utility functions to turn the reported times <br/> into miliseconds and create human readable string representations <br/> of task time used. The reported times are approximates and should <br/> be used for &quot;coarse grained&quot; measurements only. The reported user <br/> and system time are only for the current task, not for the process <br/> as a whole nor of any time spend by children of the current task.</p>

<dl> 
<dt><b>task_utime</b></dt> 
<dd>User time of the task</dd>
<dd>See <i>function::task_utime</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>task_utime</b></dt> 
<dd>User time of the task</dd>
<dd>See <i>function::task_utime</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>task_stime</b></dt> 
<dd>System time of the task</dd>
<dd>See <i>function::task_stime</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>task_stime</b></dt> 
<dd>System time of the task</dd>
<dd>See <i>function::task_stime</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>task_start_time</b></dt> 
<dd>Start time of the given task</dd>
<dd>See <i>function::task_start_time</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>cputime_to_msecs</b></dt> 
<dd>Translates the given cputime into milliseconds</dd>
<dd>See <i>function::cputime_to_msecs</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>cputime_to_usecs</b></dt> 
<dd>Translates the given cputime into microseconds</dd>
<dd>See <i>function::cputime_to_usecs</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>msecs_to_string</b></dt> 
<dd>Human readable string for given milliseconds</dd>
<dd>See <i>function::msecs_to_string</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>usecs_to_string</b></dt> 
<dd>Human readable string for given microseconds</dd>
<dd>See <i>function::usecs_to_string</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>nsecs_to_string</b></dt> 
<dd>Human readable string for given nanoseconds</dd>
<dd>See <i>function::nsecs_to_string</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>cputime_to_string</b></dt> 
<dd>Human readable string for given cputime</dd>
<dd>See <i>function::cputime_to_string</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>task_time_string</b></dt> 
<dd>Human readable string of task time usage</dd>
<dd>See <i>function::task_time_string</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>task_time_string_tid</b></dt> 
<dd>Human readable string of task time usage</dd>
<dd>See <i>function::task_time_string_tid</i>(3stap) <br/> for details.  </dd></dl> <h2>SEE ALSO</h2>
<p><i>function::task_utime</i>(3stap), <i>function::task_stime</i>(3stap), <i>function::task_start_time</i>(3stap), <i>function::cputime_to_msecs</i>(3stap), <i>function::cputime_to_usecs</i>(3stap), <i>function::msecs_to_string</i>(3stap), <i>function::usecs_to_string</i>(3stap), <i>function::nsecs_to_string</i>(3stap), <i>function::cputime_to_string</i>(3stap), <i>function::task_time_string</i>(3stap), <i>function::task_time_string_tid</i>(3stap), <i><a href="/docs/linux/man/1-stap/">stap</a></i>(1), <i>stapprobes</i>(3stap)</p>
